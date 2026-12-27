"""Generate the frosted winter divider and cozy pine-woods footer SVGs (dark + light)."""
import datetime as dt
from html import escape

from motifs import (
    cozy_cabin,
    snow_field,
    snow_keyframes,
    spruce_tree,
    starfield,
    winter_chamomile,
)
from theme import FONT, MONO, THEMES, W


def render_divider(theme: str) -> str:
    t = THEMES[theme]
    h = 28
    cx = W / 2
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img"
  aria-label="Winter section divider">
  <defs>
    <linearGradient id="divL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['divider_line']}" stop-opacity="0"/>
      <stop offset="0.35" stop-color="{t['divider_line']}" stop-opacity="0.72"/>
      <stop offset="1" stop-color="{t['ice']}" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="divR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['ice']}" stop-opacity="0.95"/>
      <stop offset="0.65" stop-color="{t['divider_line']}" stop-opacity="0.72"/>
      <stop offset="1" stop-color="{t['divider_line']}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .twinkle {{ animation: twinkle 3.8s ease-in-out infinite; }}
    @keyframes twinkle {{ 0%, 100% {{ opacity: 0.95; }} 50% {{ opacity: 0.4; }} }}
    @media (prefers-reduced-motion: reduce) {{ .twinkle {{ animation: none !important; }} }}
  </style>
  <rect x="48" y="{h / 2 - 0.75:.2f}" width="{cx - 72:.1f}" height="1.5" rx="0.75" fill="url(#divL)"/>
  <rect x="{cx + 24:.1f}" y="{h / 2 - 0.75:.2f}" width="{W - 48 - (cx + 24):.1f}" height="1.5" rx="0.75" fill="url(#divR)"/>
  <circle class="twinkle" cx="{cx - 110:.1f}" cy="{h / 2:.1f}" r="2.1" fill="{t['gold']}" style="animation-delay:-0.5s"/>
  <circle class="twinkle" cx="{cx - 56:.1f}" cy="{h / 2:.1f}" r="1.8" fill="{t['ice']}" style="animation-delay:-1.7s"/>
  <circle class="twinkle" cx="{cx + 56:.1f}" cy="{h / 2:.1f}" r="1.8" fill="{t['ice']}" style="animation-delay:-2.4s"/>
  <circle class="twinkle" cx="{cx + 110:.1f}" cy="{h / 2:.1f}" r="2.1" fill="{t['gold']}" style="animation-delay:-1.1s"/>
  {winter_chamomile(cx, h / 2, 9.5, t, spin=False)}
</svg>
"""


def render_footer(login: str, theme: str, today: dt.date) -> str:
    t = THEMES[theme]
    is_dark = theme == "dark"
    h = 104
    year_span = f"{today.year} / {today.year + 1}" if today.month == 12 else str(today.year)

    rim = t["pine_rim"]
    trees = "".join([
        spruce_tree(36, 94, 64, 32, t["pine_mid"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=0.94, rim_stroke=rim),
        spruce_tree(78, 96, 54, 28, t["pine_front"], t["snow_cap"], t["snow_shade"], tiers=3, opacity=1.0, rim_stroke=rim),
        spruce_tree(118, 97, 42, 22, t["pine_back"], t["snow_cap"], t["snow_shade"], tiers=3, opacity=0.84),
        spruce_tree(742, 97, 44, 24, t["pine_back"], t["snow_cap"], t["snow_shade"], tiers=3, opacity=0.84),
        spruce_tree(784, 96, 58, 30, t["pine_front"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=1.0, rim_stroke=rim),
        spruce_tree(826, 94, 68, 34, t["pine_mid"], t["snow_cap"], t["snow_shade"], tiers=4, opacity=0.96, rim_stroke=rim),
    ])

    cabin = cozy_cabin(168, 86, 0.68, t)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img"
  aria-label="Winter in the Chamomile Woods footer">
  <defs>
    <clipPath id="footClip"><rect width="{W}" height="{h}" rx="20"/></clipPath>
    <linearGradient id="footSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['sky_top']}"/>
      <stop offset="1" stop-color="{t['sky_bot']}"/>
    </linearGradient>
    <filter id="warmGlow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="3.5"/>
    </filter>
  </defs>
  <style>
    text {{ font-family: {FONT}; fill: {t['muted']}; }}
    .foot-title {{ font-size: 13.5px; font-weight: 600; fill: {t['text']}; letter-spacing: 0.02em; }}
    .foot-sub {{ font-family: {MONO}; font-size: 11px; fill: {t['muted']}; letter-spacing: 0.06em; }}
    {snow_keyframes(h + 24)}
  </style>

  <g clip-path="url(#footClip)">
    <rect width="{W}" height="{h}" fill="url(#footSky)"/>
    {starfield(W, 66, 16, t, seed=88, opacity_scale=0.85 if is_dark else 0.4, exclude_boxes=[(260, 22, 600, 74)])}
    <path d="M 0,88 Q 160,72 340,86 Q 520,96 700,82 Q 790,74 860,82 L 860,{h} L 0,{h} Z"
          fill="{t['mountain_near']}" opacity="0.72"/>
    {trees}
    <path d="M 0,88 Q 180,79 430,90 Q 680,79 860,88 L 860,{h} L 0,{h} Z"
          fill="{t['snow_ground2']}" opacity="0.90"/>
    {cabin}
    <path d="M 0,95 Q 240,88 430,97 Q 640,88 860,95 L 860,{h} L 0,{h} Z"
          fill="{t['snow_ground1']}"/>
    {snow_field(W, h, 16, t, seed=314, center_dim_box=(250, 610))}

    <text x="{W / 2:.1f}" y="44" text-anchor="middle" class="foot-title">Winter in the Chamomile Woods</text>
    <text x="{W / 2:.1f}" y="64" text-anchor="middle" class="foot-sub">❄&#xFE0E; {escape(login)} · {escape(year_span)} · happy building</text>
  </g>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="20" fill="none" stroke="{t['stroke']}"/>
</svg>
"""
