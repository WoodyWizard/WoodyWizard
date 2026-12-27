#!/usr/bin/env python3
"""Generate winter profile SVGs (hero, dashboard, divider, footer) from GitHub GraphQL API.

Usage: GITHUB_TOKEN=... python3 scripts/dashboard.py [login]
Only public data is used; private repositories never appear by name.
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from html import escape
from pathlib import Path

from footer import render_divider, render_footer
from hero import render_hero
from motifs import winter_chamomile
from theme import (
    FONT,
    MONO,
    THEMES,
    W,
    calibrate_lang_color,
    seasonal_short,
)

LOGIN = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GH_LOGIN", "WoodyWizard")
OUT = Path(__file__).resolve().parent.parent / "assets"
# Markup and build files skew the language bar, so they are left out.
SKIP_LANGS = {"HTML", "CSS", "Makefile", "CMake", "Meson", "Vim Script", "Dockerfile"}
WEEKDAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    createdAt
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        forkCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def fetch():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GITHUB_TOKEN is not set")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        sys.exit(json.dumps(data["errors"], indent=2))
    return data["data"]["user"]


def streaks(days):
    """Return (current, longest) streak in days. Today without activity yet doesn't break it."""
    longest = run = 0
    for d in days:
        run = run + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, run)
    current = 0
    tail = list(reversed(days))
    if tail and tail[0]["contributionCount"] == 0:
        tail = tail[1:]
    for d in tail:
        if d["contributionCount"] == 0:
            break
        current += 1
    return current, longest


def collect(user):
    cc = user["contributionsCollection"]
    weeks = cc["contributionCalendar"]["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    repos = user["repositories"]["nodes"]
    langs = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            if name in SKIP_LANGS:
                continue
            item = langs.setdefault(name, {"size": 0, "color": e["node"]["color"] or "#8b949e"})
            item["size"] += e["size"]
    total = sum(v["size"] for v in langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1]["size"])[:6]
    rest = 1 - sum(v["size"] for _, v in top) / total
    languages = [(n, v["color"], v["size"] / total) for n, v in top]
    if rest > 0.005:
        languages.append(("Other", "#6e7681", rest))

    weekday_counts = [0] * 7
    for d in days:
        wd = dt.date.fromisoformat(d["date"]).weekday()  # Mon=0 .. Sun=6
        weekday_counts[wd] += d["contributionCount"]

    current, longest = streaks(days)
    best = max(days, key=lambda d: d["contributionCount"]) if days else None
    return {
        "name": user["name"] or LOGIN,
        "since": user["createdAt"][:4],
        "followers": user["followers"]["totalCount"],
        "contrib": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "reviews": cc["totalPullRequestReviewContributions"],
        "issues": cc["totalIssueContributions"],
        "private": cc["restrictedContributionsCount"],
        "repos": user["repositories"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in repos),
        "forks": sum(r["forkCount"] for r in repos),
        "current": current,
        "longest": longest,
        "best": best,
        "weekdays": list(zip(WEEKDAY_NAMES, weekday_counts)),
        "languages": languages,
        "active_days": sum(1 for d in days if d["contributionCount"] > 0),
    }


def fmt_int(n: int) -> str:
    return f"{n:,}"


def fmt_best_date(best: dict | None) -> str:
    if not best or not best.get("contributionCount"):
        return "in the last year"
    d = dt.date.fromisoformat(best["date"])
    return f"peak: {fmt_int(best['contributionCount'])} on {d:%b %d}"


def tile(x: float, y: float, w: float, h: float, label: str, value_markup: str, sub: str, color: str, t: dict) -> str:
    return f"""
  <g>
    <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="14"
          fill="{t['card']}" stroke="{t['stroke']}"/>
    <path d="M {x + 14:.1f},{y + 1:.1f} L {x + w - 14:.1f},{y + 1:.1f}"
          stroke="{t['frost_edge']}" stroke-opacity="0.22" stroke-width="1"/>
    <rect x="{x:.1f}" y="{y + 18:.1f}" width="4" height="{h - 36:.1f}" rx="2" fill="{color}"/>
    <text x="{x + 18:.1f}" y="{y + 27:.1f}" class="label">{escape(label)}</text>
    <text x="{x + 18:.1f}" y="{y + 62:.1f}" class="big">{value_markup}</text>
    <text x="{x + 18:.1f}" y="{y + 83:.1f}" class="small">{escape(sub)}</text>
  </g>"""


def render_dashboard(s: dict, theme: str, today: dt.date) -> str:
    t = THEMES[theme]
    h = 334
    pad = 24
    inner_w = W - 2 * pad  # 812
    season_tag = seasonal_short(today)
    tag_w = max(112, len(season_tag) * 7.6 + 44)
    tag_x = W - pad - 54 - tag_w  # comfortably left of the spinning snowflake crest

    parts = [f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img"
  aria-label="{escape(s['name'])} GitHub winter telemetry">
  <title>{escape(s['name'])} · Winter telemetry</title>
  <defs>
    <clipPath id="dashClip"><rect width="{W}" height="{h}" rx="20"/></clipPath>
    <linearGradient id="dashBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['bg1']}"/>
      <stop offset="1" stop-color="{t['bg2']}"/>
    </linearGradient>
    <linearGradient id="barIce" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['bar_top']}"/>
      <stop offset="1" stop-color="{t['bar_bot']}"/>
    </linearGradient>
    <linearGradient id="barPeak" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['bar_peak_top']}"/>
      <stop offset="1" stop-color="{t['bar_peak_bot']}"/>
    </linearGradient>
  </defs>
  <style>
    text {{ font-family: {FONT}; fill: {t['text']}; }}
    .title {{ font-size: 21px; font-weight: 700; }}
    .label {{ font-size: 11px; fill: {t['muted']}; letter-spacing: 0.08em; text-transform: uppercase; font-weight: 600; }}
    .big {{ font-family: {MONO}; font-size: 28px; font-weight: 700; }}
    .small {{ font-size: 11.5px; fill: {t['muted']}; }}
    .mono {{ font-family: {MONO}; font-size: 12.5px; fill: {t['muted']}; }}
    .tag-txt {{ font-family: {MONO}; font-size: 11px; font-weight: 600; fill: {t['ice']}; }}
    .wd-lbl {{ font-family: {MONO}; font-size: 10.5px; fill: {t['muted']}; }}
    .wd-peak {{ fill: {t['gold']}; font-weight: 700; }}
    .star-gold {{ fill: {t['gold']}; }}
    .spin {{ animation: spin 36s linear infinite; }}
    .blink {{ animation: blink 1.1s steps(1) infinite; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .spin, .blink {{ animation: none !important; }}
    }}
  </style>

  <g clip-path="url(#dashClip)">
    <rect width="{W}" height="{h}" fill="url(#dashBg)"/>

    <!-- Header -->
    <text x="{pad}" y="44" class="title">~/{escape(LOGIN)} <tspan fill="{t['ice']}">$</tspan> stats --winter<tspan dx="5" class="blink" fill="{t['gold']}">▌</tspan></text>
    <text x="{pad}" y="67" class="mono">on GitHub since {s['since']} · {s['followers']} followers · {s['active_days']} active days · updated {today:%Y-%m-%d}</text>

    <!-- Seasonal badge + rotating winter-chamomile snowflake -->
    <rect x="{tag_x:.1f}" y="27" width="{tag_w:.1f}" height="24" rx="12"
          fill="{t['pill_bg']}" stroke="{t['pill_stroke']}"/>
    <text x="{tag_x + tag_w / 2:.1f}" y="42.8" text-anchor="middle" class="tag-txt">❄&#xFE0E; {escape(season_tag)}</text>
    {winter_chamomile(W - pad - 20, 44, 18.5, t, spin=True, dur=36)}
"""]

    # Row 1: 4 equal stat tiles aligned strictly to [pad .. W - pad]
    gap = 12
    tw = (inner_w - 3 * gap) / 4  # 194.0
    tiles = [
        ("Contributions (1y)", escape(fmt_int(s["contrib"])), fmt_best_date(s["best"]), t["ice"]),
        ("Current streak", escape(f"{s['current']}d"), f"longest: {s['longest']} days", t["gold"]),
        ("Stars earned", f'<tspan class="star-gold">★</tspan> {escape(fmt_int(s["stars"]))}', f"{s['repos']} public repos · {s['forks']} forks", t["pine_mint"]),
        ("Commits", escape(fmt_int(s["commits"])), f"{s['issues']} issues · {s['prs']} PRs · {s['private']} priv", t["ice_deep"]),
    ]
    for i, (label, value, sub, color) in enumerate(tiles):
        parts.append(tile(pad + i * (tw + gap), 88, tw, 96, label, value, sub, color, t))

    # Row 2: Two complementary high-signal cards (zero heatmap repetition!)
    by = 198
    bh = 114
    lw = 368
    rw = inner_w - lw - gap  # 432
    rx_panel = pad + lw + gap  # 404

    # Left panel: Weekly Rhythm (Mon..Sun)
    wds = s["weekdays"]
    peak_day, peak_val = max(wds, key=lambda kv: kv[1]) if wds else ("Fri", 0)
    max_wd = max((v for _, v in wds), default=1) or 1
    parts.append(f"""
  <g>
    <rect x="{pad}" y="{by}" width="{lw}" height="{bh}" rx="14" fill="{t['card']}" stroke="{t['stroke']}"/>
    <path d="M {pad + 14},{by + 1} L {pad + lw - 14},{by + 1}" stroke="{t['frost_edge']}" stroke-opacity="0.2" stroke-width="1"/>
    <text x="{pad + 18}" y="{by + 24}" class="label">Weekly rhythm</text>
    <text x="{pad + lw - 18}" y="{by + 24}" class="small" text-anchor="end">peak: {peak_day} ({fmt_int(peak_val)})</text>
""")
    chart_x = pad + 20
    chart_w = lw - 40
    slot = chart_w / 7
    bar_w = 26
    track_top = by + 37
    track_h = 50
    for idx, (day_name, val) in enumerate(wds):
        bx = chart_x + idx * slot + (slot - bar_w) / 2
        cx_bar = bx + bar_w / 2
        is_peak = val == peak_val and val > 0
        bar_h = max(7.0, track_h * (val / max_wd)) if val > 0 else 4.0
        bar_y = track_top + track_h - bar_h
        fill_id = "url(#barPeak)" if is_peak else "url(#barIce)"
        lbl_cls = "wd-lbl wd-peak" if is_peak else "wd-lbl"
        cap_op = "0.52" if (theme == "light" and is_peak) else ("0.68" if theme == "light" else "0.80")
        parts.append(
            f'    <rect x="{bx:.1f}" y="{track_top}" width="{bar_w}" height="{track_h}" rx="5.5" fill="{t["bar_track"]}"/>'
            f'    <rect x="{bx:.1f}" y="{bar_y:.1f}" width="{bar_w}" height="{bar_h:.1f}" rx="5.5" fill="{fill_id}">'
            f'<title>{day_name}: {fmt_int(val)} contributions</title></rect>'
            f'    <path d="M {bx + 4.0:.1f},{bar_y + 2.8:.1f} Q {cx_bar:.1f},{bar_y + 1.2:.1f} {bx + bar_w - 4.0:.1f},{bar_y + 2.8:.1f}" '
            f'fill="none" stroke="{t["snow_cap"]}" stroke-width="1.8" stroke-linecap="round" opacity="{cap_op}"/>'
        )
        if is_peak:
            parts.append(f'    <circle cx="{cx_bar:.1f}" cy="{track_top - 5.5:.1f}" r="2.2" fill="{t["gold"]}"/>')
        parts.append(f'    <text x="{cx_bar:.1f}" y="{by + 102}" text-anchor="middle" class="{lbl_cls}">{day_name}</text>')
    parts.append("  </g>")

    # Right panel: Top Languages
    parts.append(f"""
  <g>
    <rect x="{rx_panel}" y="{by}" width="{rw}" height="{bh}" rx="14" fill="{t['card']}" stroke="{t['stroke']}"/>
    <path d="M {rx_panel + 14},{by + 1} L {rx_panel + rw - 14},{by + 1}" stroke="{t['frost_edge']}" stroke-opacity="0.2" stroke-width="1"/>
    <text x="{rx_panel + 18}" y="{by + 24}" class="label">Top languages</text>
    <text x="{rx_panel + rw - 18}" y="{by + 24}" class="small" text-anchor="end">public repos</text>
""")
    lbx = rx_panel + 18
    lbw = rw - 36  # 396
    lby = by + 38
    parts.append(
        f'    <clipPath id="langBar"><rect x="{lbx}" y="{lby}" width="{lbw}" height="12" rx="6"/></clipPath>'
        f'    <g clip-path="url(#langBar)">'
    )
    cur = float(lbx)
    for name, raw_color, share in s["languages"]:
        col = calibrate_lang_color(name, raw_color, theme)
        seg = lbw * share
        parts.append(f'      <rect x="{cur:.1f}" y="{lby}" width="{seg + 0.6:.1f}" height="12" fill="{col}"/>')
        cur += seg
    # Delicate ice-gloss sheen along top of language bar
    parts.append(
        f'      <rect x="{lbx}" y="{lby}" width="{lbw}" height="4" fill="#ffffff" opacity="0.16"/>'
        f'    </g>'
    )
    col_w = lbw / 3
    for i, (name, raw_color, share) in enumerate(s["languages"][:6]):
        col_i, row_i = i % 3, i // 3
        lx = lbx + col_i * col_w
        ly = by + 75 + row_i * 22
        col = calibrate_lang_color(name, raw_color, theme)
        parts.append(
            f'    <circle cx="{lx + 4.5:.1f}" cy="{ly - 4:.1f}" r="4.2" fill="{col}" stroke="{t["lang_dot_stroke"]}" stroke-width="0.9"/>'
            f'    <text x="{lx + 14:.1f}" y="{ly}" class="small">{escape(name)} '
            f'<tspan class="mono" style="font-size:11px">{share * 100:.1f}%</tspan></text>'
        )
    parts.append("  </g>")

    parts.append(f"""  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="20" fill="none" stroke="{t['stroke']}"/>
  <path d="M 32,1.5 L {W - 32},1.5" stroke="{t['frost_edge']}" stroke-opacity="0.24" stroke-width="1"/>
</svg>
""")
    return "\n".join(parts)


def main():
    stats = collect(fetch())
    today = dt.date.today()
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (OUT / f"hero-{theme}.svg").write_text(render_hero(LOGIN, theme, today), encoding="utf-8")
        (OUT / f"dashboard-{theme}.svg").write_text(render_dashboard(stats, theme, today), encoding="utf-8")
        (OUT / f"divider-{theme}.svg").write_text(render_divider(theme), encoding="utf-8")
        (OUT / f"footer-{theme}.svg").write_text(render_footer(LOGIN, theme, today), encoding="utf-8")
    print(
        f"winter profile updated: {stats['contrib']} contributions, "
        f"streak {stats['current']}d, ★{stats['stars']}"
    )


if __name__ == "__main__":
    main()
