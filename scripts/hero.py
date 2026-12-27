"""Generate the animated winter hero banner SVGs (dark + light)."""
import datetime as dt
from html import escape

from motifs import (
    cozy_cabin,
    fairy_garland,
    snow_field,
    snow_keyframes,
    spruce_tree,
    starfield,
    winter_chamomile,
)
from theme import FONT, MONO, THEMES, W, seasonal_label

H = 228

TAGLINES = [
    "Co-op modding SPORE &amp; hacking Zen Browser",
    "Building bridges between AI agents and GNOME",
    "Crafting offline-first Android apps in Kotlin",
    "C++ · Python · Kotlin · Rust · Lua · JavaScript",
]


def render_hero(login: str, theme: str, today: dt.date) -> str:
    t = THEMES[theme]
    is_dark = theme == "dark"
    badge = seasonal_label(today)

    aurora_markup = (
        f"""
    <g class="aurora" filter="url(#auroraBlur)">
      <path d="M 40,46 Q 210,10 380,44 T 740,26 L 780,68 Q 560,96 360,72 T 20,86 Z"
            fill="url(#auroraGrad)" opacity="0.52"/>
      <path d="M 160,18 Q 360,54 560,22 T 850,52 L 840,86 Q 620,62 420,84 T 130,54 Z"
            fill="url(#auroraGrad2)" opacity="0.34"/>
    </g>"""
        if is_dark
        else f"""
    <g class="aurora" filter="url(#auroraBlur)">
      <ellipse cx="430" cy="188" rx="250" ry="62" fill="{t['gold']}" opacity="0.16"/>
      <path d="M 80,34 Q 280,10 460,36 T 820,24 L 820,58 Q 520,76 320,56 T 80,66 Z"
            fill="url(#auroraGrad)" opacity="0.32"/>
    </g>"""
    )

    # Distant alpine ridge dipping cleanly in the center so hero typography breathes
    mountains = f"""
    <path d="M 0,192 L 66,154 L 138,176 L 212,158 L 290,182 L 368,188 L 430,194
             L 502,188 L 580,178 L 656,154 L 734,174 L 804,148 L 860,174 L 860,228 L 0,228 Z"
          fill="{t['mountain_far']}" opacity="0.72"/>
    <path d="M 0,204 L 88,172 L 176,192 L 266,184 L 352,200 L 430,205
             L 518,199 L 614,180 L 704,190 L 784,166 L 860,188 L 860,228 L 0,228 Z"
          fill="{t['mountain_near']}" opacity="0.88"/>
    """

    # Layered snow-dusted spruces framing left & right edges (wide open center 190..670)
    rim = t["pine_rim"]
    trees = "".join([
        # Left back layer
        spruce_tree(112, 206, 98, 46, t["pine_back"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=0.85),
        spruce_tree(158, 210, 68, 34, t["pine_back"], t["snow_cap"], t["snow_shade"], tiers=3, opacity=0.80),
        # Left mid/front layer
        spruce_tree(28, 210, 118, 56, t["pine_mid"], t["snow_cap"], t["snow_shade"], tiers=5, opacity=0.96, rim_stroke=rim),
        spruce_tree(72, 212, 108, 52, t["pine_front"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=1.0, rim_stroke=rim),
        spruce_tree(134, 214, 78, 38, t["pine_front"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=0.98, rim_stroke=rim),
        # Right back layer
        spruce_tree(756, 204, 104, 48, t["pine_back"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=0.86),
        spruce_tree(674, 210, 64, 32, t["pine_back"], t["snow_cap"], t["snow_shade"], tiers=3, opacity=0.82),
        # Right mid/front layer
        spruce_tree(834, 210, 120, 56, t["pine_mid"], t["snow_cap"], t["snow_shade"], tiers=5, opacity=0.96, rim_stroke=rim),
        spruce_tree(792, 212, 104, 50, t["pine_front"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=1.0, rim_stroke=rim),
    ])

    # Tiny cozy snow-roofed cabin perched clearly on the snowbank in the right pine clearing
    cabin = cozy_cabin(720, 198, 0.90, t)

    # Back & foreground rolling snowbanks (cabin sits cleanly between them!)
    snowbank_back = (
        f'<path d="M 0,198 Q 120,186 248,204 Q 340,214 430,214 Q 528,214 632,201 Q 748,188 860,196 L 860,228 L 0,228 Z" '
        f'fill="{t["snow_ground2"]}" opacity="0.90"/>'
    )
    snowbank_front = (
        f'<path d="M 0,210 Q 140,198 290,214 Q 430,222 580,213 Q 730,205 860,211 L 860,228 L 0,228 Z" '
        f'fill="{t["snow_ground1"]}"/>'
    )

    # Top corner fairy-light garlands (keep central 245..615 open and clean)
    garlands = (
        fairy_garland(-6, 18, 118, 52, 246, -4, 6, t, phase_offset=0)
        + fairy_garland(614, -4, 742, 52, 866, 18, 6, t, phase_offset=3)
    )

    # Cycling terminal tagline lines inside frosted glass pill (negative delays prevent first-cycle snap!)
    tagline_nodes = []
    for idx, line in enumerate(TAGLINES):
        delay_str = f"-{16 - idx * 4}s" if idx > 0 else "0s"
        tagline_nodes.append(
            f'<text x="438" y="176" text-anchor="middle" class="pill-mono cycle-{idx + 1}" '
            f'style="animation-delay:{delay_str}">{line}</text>'
        )

    title_shadow = ' filter="url(#textGlow)"' if is_dark else ""
    pill_w = max(254, len(badge) * 7.6 + 52)
    pill_x = (W - pill_w) / 2

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
  aria-label="{escape(login)} - Winter in the Chamomile Woods">
  <title>{escape(login)} · Winter in the Chamomile Woods</title>
  <defs>
    <clipPath id="heroClip"><rect width="{W}" height="{H}" rx="20"/></clipPath>
    <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['sky_top']}"/>
      <stop offset="0.58" stop-color="{t['sky_mid']}"/>
      <stop offset="1" stop-color="{t['sky_bot']}"/>
    </linearGradient>
    <linearGradient id="auroraGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['aurora1']}" stop-opacity="0"/>
      <stop offset="0.28" stop-color="{t['aurora1']}" stop-opacity="0.7"/>
      <stop offset="0.55" stop-color="{t['aurora2']}" stop-opacity="0.75"/>
      <stop offset="0.82" stop-color="{t['aurora3']}" stop-opacity="0.55"/>
      <stop offset="1" stop-color="{t['aurora3']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="auroraGrad2" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['aurora2']}" stop-opacity="0"/>
      <stop offset="0.4" stop-color="{t['aurora2']}" stop-opacity="0.7"/>
      <stop offset="0.75" stop-color="{t['aurora1']}" stop-opacity="0.6"/>
      <stop offset="1" stop-color="{t['aurora1']}" stop-opacity="0"/>
    </linearGradient>
    <filter id="auroraBlur" x="-30%" y="-40%" width="160%" height="180%">
      <feGaussianBlur stdDeviation="16"/>
    </filter>
    <filter id="warmGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="4.5"/>
    </filter>
    <filter id="textGlow" x="-20%" y="-30%" width="140%" height="160%">
      <feDropShadow dx="0" dy="2" stdDeviation="4" flood-color="#040b14" flood-opacity="0.65"/>
    </filter>
  </defs>
  <style>
    text {{ font-family: {FONT}; fill: {t['text']}; }}
    .hero-title {{ font-size: 44px; font-weight: 800; letter-spacing: 0.015em; }}
    .hero-sub {{ font-size: 14.5px; font-weight: 500; fill: {t['muted']}; letter-spacing: 0.02em; }}
    .badge-txt {{ font-family: {MONO}; font-size: 10.5px; font-weight: 600; fill: {t['ice']}; letter-spacing: 0.09em; }}
    .pill-prompt {{ font-family: {MONO}; font-size: 13px; font-weight: 700; fill: {t['gold']}; }}
    .pill-mono {{ font-family: {MONO}; font-size: 12.5px; font-weight: 500; fill: {t['text']}; }}
    .cycle-1 {{ opacity: 1; animation: cycle4 16s ease-in-out infinite; }}
    .cycle-2, .cycle-3, .cycle-4 {{ opacity: 0; animation: cycle4 16s ease-in-out infinite; }}
    @keyframes cycle4 {{
      0%, 21% {{ opacity: 1; }}
      25%, 96% {{ opacity: 0; }}
      100% {{ opacity: 1; }}
    }}
    {snow_keyframes(
        H + 30,
        extra_reduced_motion=".cycle-1 { animation: none !important; opacity: 1 !important; } "
        ".cycle-2, .cycle-3, .cycle-4 { animation: none !important; opacity: 0 !important; }",
    )}
  </style>

  <g clip-path="url(#heroClip)">
    <rect width="{W}" height="{H}" fill="url(#skyGrad)"/>
    {aurora_markup}
    {starfield(W, 134, 24, t, seed=19, opacity_scale=0.95 if is_dark else 0.45, exclude_boxes=[(210, 16, 650, 150)])}
    {mountains}
    {trees}
    {snowbank_back}
    {cabin}
    {snowbank_front}
    {garlands}
    {snow_field(W, H, 26, t, seed=2027, center_dim_box=(210, 650))}

    <!-- Top seasonal frosted badge -->
    <g>
      <rect x="{pill_x:.1f}" y="22" width="{pill_w:.1f}" height="23" rx="11.5"
            fill="{t['pill_bg']}" fill-opacity="0.82" stroke="{t['pill_stroke']}" stroke-width="1"/>
      <text x="{W / 2:.1f}" y="37.2" text-anchor="middle" class="badge-txt">❄&#xFE0E; {escape(badge)}</text>
    </g>

    <!-- Main title flanked by rotating winter-chamomile snowflakes -->
    {winter_chamomile(244, 88, 13.5, t, spin=True, dur=34)}
    {winter_chamomile(616, 88, 13.5, t, spin=True, dur=34)}
    <text x="{W / 2:.1f}" y="102" text-anchor="middle" class="hero-title"{title_shadow}>{escape(login)}</text>
    <text x="{W / 2:.1f}" y="131" text-anchor="middle" class="hero-sub">AI tinkerer · desktop bridges · game mods · systems</text>

    <!-- Frosted terminal tagline pill -->
    <g>
      <rect x="208" y="155" width="444" height="33" rx="16.5"
            fill="{t['pill_bg']}" fill-opacity="0.84" stroke="{t['pill_stroke']}" stroke-width="1"/>
      <text x="228" y="176" class="pill-prompt">❯</text>
      {''.join(tagline_nodes)}
    </g>
  </g>

  <!-- Crisp outer border + subtle top frost sheen -->
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{t['stroke']}"/>
  <path d="M 32,1.5 L {W - 32},1.5" stroke="{t['frost_edge']}" stroke-opacity="0.28" stroke-width="1"/>
</svg>
"""
