"""Reusable winter vector motifs: snowflake-chamomile, spruces, cabin, fairy lights, snow."""
import math
import random


def winter_chamomile(cx: float, cy: float, r: float, t: dict, spin: bool = True, dur: int = 32) -> str:
    """Crystalline 6-point snowflake fused with a warm golden chamomile core."""
    arms = []
    for i in range(6):
        ang = i * 60
        b1 = r * 0.52
        b2 = r * 0.78
        w1 = r * 0.24
        w2 = r * 0.16
        arms.append(
            f'<g transform="rotate({ang})">'
            f'<line x1="0" y1="{-r * 0.28:.1f}" x2="0" y2="{-r:.1f}" '
            f'stroke="{t["flake"]}" stroke-width="{max(1.2, r * 0.085):.2f}" stroke-linecap="round"/>'
            f'<path d="M {-w1:.1f},{-b1 - w1 * 0.72:.1f} L 0,{-b1:.1f} L {w1:.1f},{-b1 - w1 * 0.72:.1f}" '
            f'fill="none" stroke="{t["flake"]}" stroke-width="{max(1.0, r * 0.068):.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M {-w2:.1f},{-b2 - w2 * 0.72:.1f} L 0,{-b2:.1f} L {w2:.1f},{-b2 - w2 * 0.72:.1f}" '
            f'fill="none" stroke="{t["flake"]}" stroke-width="{max(0.9, r * 0.058):.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="{-r:.1f}" r="{max(1.0, r * 0.065):.2f}" fill="{t["flake"]}"/>'
            f'</g>'
        )
    petals = []
    for i in range(6):
        ang = i * 60 + 30
        petals.append(
            f'<ellipse cx="0" cy="{-r * 0.44:.1f}" rx="{r * 0.11:.2f}" ry="{r * 0.22:.2f}" '
            f'transform="rotate({ang})" fill="{t["flake"]}" opacity="0.58"/>'
        )
    inner = (
        "".join(petals)
        + "".join(arms)
        + f'<circle r="{r * 0.25:.2f}" fill="{t["flake_core"]}"/>'
        + f'<circle cx="{-r * 0.06:.2f}" cy="{-r * 0.06:.2f}" r="{r * 0.09:.2f}" fill="#fff7d6" opacity="0.8"/>'
    )
    if spin:
        return (
            f'<g transform="translate({cx:.1f},{cy:.1f})">'
            f'<g class="spin" style="animation-duration:{dur}s">{inner}</g></g>'
        )
    return f'<g transform="translate({cx:.1f},{cy:.1f})">{inner}</g>'


def spruce_tree(
    cx: float,
    base_y: float,
    height: float,
    width: float,
    fill: str,
    snow_fill: str,
    snow_shade: str,
    tiers: int = 4,
    opacity: float = 1.0,
    rim_stroke: str = "",
) -> str:
    """Multi-tiered snow-laden Nordic spruce with scalloped boughs and organic snow frosting."""
    parts = [f'<g opacity="{opacity:.2f}">']
    trunk_w = max(2.8, width * 0.13)
    trunk_h = height * 0.18
    parts.append(
        f'<rect x="{cx - trunk_w / 2:.1f}" y="{base_y - trunk_h:.1f}" '
        f'width="{trunk_w:.1f}" height="{trunk_h + 4:.1f}" rx="1.2" fill="{fill}"/>'
    )
    top_y = base_y - height
    foliage_h = height * 0.87
    rim_attr = f' stroke="{rim_stroke}" stroke-width="0.8" stroke-opacity="0.45"' if rim_stroke else ""
    for i in range(tiers):
        frac_top = i / (tiers + 0.45)
        frac_bot = (i + 1.48) / (tiers + 0.45)
        ty = top_y + foliage_h * frac_top
        by = top_y + foliage_h * min(1.0, frac_bot)
        hw = (width * 0.5) * (0.38 + 0.62 * ((i + 1) / tiers))
        droop = (by - ty) * 0.14
        # Rich overlapping foliage silhouette with gentle curved underside boughs
        d = (
            f"M {cx:.1f},{ty:.1f} "
            f"Q {cx + hw * 0.50:.1f},{ty + (by - ty) * 0.58:.1f} {cx + hw:.1f},{by:.1f} "
            f"Q {cx + hw * 0.44:.1f},{by + droop:.1f} {cx:.1f},{by - droop * 0.3:.1f} "
            f"Q {cx - hw * 0.44:.1f},{by + droop:.1f} {cx - hw:.1f},{by:.1f} "
            f"Q {cx - hw * 0.50:.1f},{ty + (by - ty) * 0.58:.1f} {cx:.1f},{ty:.1f} Z"
        )
        parts.append(f'<path d="{d}" fill="{fill}"{rim_attr}/>')
        # Organic snow frosting along upper bough shoulders (keeps foliage clearly readable!)
        snow_depth = (by - ty) * (0.34 if i == 0 else 0.23)
        shw = hw * (0.48 if i == 0 else 0.58)
        sy = ty + snow_depth
        sd = (
            f"M {cx:.1f},{ty:.1f} "
            f"Q {cx + shw * 0.52:.1f},{ty + snow_depth * 0.52:.1f} {cx + shw:.1f},{sy:.1f} "
            f"Q {cx + shw * 0.44:.1f},{sy + 2.4:.1f} {cx + shw * 0.12:.1f},{sy - 1.2:.1f} "
            f"Q {cx - shw * 0.36:.1f},{sy + 2.6:.1f} {cx - shw:.1f},{sy:.1f} "
            f"Q {cx - shw * 0.52:.1f},{ty + snow_depth * 0.52:.1f} {cx:.1f},{ty:.1f} Z"
        )
        parts.append(f'<path d="{sd}" fill="{snow_fill}" opacity="0.88"/>')
        if i == 0 or i == tiers - 1:
            parts.append(
                f'<path d="M {cx - shw * 0.68:.1f},{sy + 0.6:.1f} '
                f'Q {cx:.1f},{sy + 2.2:.1f} {cx + shw * 0.68:.1f},{sy + 0.6:.1f}" '
                f'fill="none" stroke="{snow_shade}" stroke-width="0.9" opacity="0.55"/>'
            )
    parts.append("</g>")
    return "".join(parts)


def cozy_cabin(x: float, y: float, scale: float, t: dict, glow_filter: str = "warmGlow") -> str:
    """Small snow-roofed timber woods cabin with glowing warm paned window and chimney smoke."""
    roof_stroke = (
        f' stroke="{t["cabin_roof_stroke"]}" stroke-width="1.0" stroke-linejoin="round"'
        if t.get("cabin_roof_stroke") and t["cabin_roof_stroke"] != "none"
        else ""
    )
    return (
        f'<g transform="translate({x:.1f},{y:.1f}) scale({scale:.2f})">'
        # Chimney + subtle rising smoke wisps (centered at local 0,0 so scale stays over chimney!)
        f'<rect x="17" y="-26" width="6" height="14" rx="1" fill="{t["cabin_wall"]}"/>'
        f'<rect x="16" y="-27" width="8" height="3" rx="1" fill="{t["cabin_roof"]}"{roof_stroke}/>'
        f'<g transform="translate(20,-31)"><circle class="smoke1" cx="0" cy="0" r="2.5" fill="{t["smoke"]}" opacity="0.42"/></g>'
        f'<g transform="translate(21,-33)"><circle class="smoke2" cx="0" cy="0" r="2.8" fill="{t["smoke"]}" opacity="0.34"/></g>'
        # Warm light spill onto snow below
        f'<ellipse cx="0" cy="4" rx="22" ry="6" fill="{t["window_halo"]}" opacity="0.24" filter="url(#{glow_filter})"/>'
        # Timber walls
        f'<rect x="-22" y="-18" width="44" height="22" rx="1.5" fill="{t["cabin_wall"]}"/>'
        # Pitched roof + thick snow overhang
        f'<polygon points="-28,-16 0,-34 28,-16" fill="{t["cabin_wall"]}"/>'
        f'<path d="M -30,-15 Q -15,-27 0,-36 Q 15,-27 30,-15 Q 27,-11 22,-13 L 0,-28 L -22,-13 Q -27,-11 -30,-15 Z" '
        f'fill="{t["cabin_roof"]}"{roof_stroke}/>'
        # Glowing paned window
        f'<rect x="-8" y="-12" width="16" height="11" rx="1.5" fill="{t["window_halo"]}" opacity="0.55" filter="url(#{glow_filter})"/>'
        f'<rect x="-7" y="-11" width="14" height="9" rx="1.2" fill="{t["window_glow"]}"/>'
        f'<line x1="0" y1="-11" x2="0" y2="-2" stroke="{t["cabin_wall"]}" stroke-width="1.3"/>'
        f'<line x1="-7" y1="-6.5" x2="7" y2="-6.5" stroke="{t["cabin_wall"]}" stroke-width="1.3"/>'
        # Tiny arched door
        f'<path d="M 11,4 L 11,-7 Q 14.5,-10 18,-7 L 18,4 Z" fill="#0b1824" opacity="0.55"/>'
        f'</g>'
    )


def fairy_garland(
    x0: float,
    y0: float,
    cx: float,
    cy: float,
    x1: float,
    y1: float,
    count: int,
    t: dict,
    phase_offset: int = 0,
    glow_filter: str = "warmGlow",
) -> str:
    """Delicate quadratic catenary string of twinkling New Year fairy lights."""
    colors = [t["gold"], t["ice"], t["gold"], t["berry"], t["gold"], t["pine_mint"]]
    parts = [
        f'<path d="M {x0:.1f},{y0:.1f} Q {cx:.1f},{cy:.1f} {x1:.1f},{y1:.1f}" '
        f'fill="none" stroke="{t["wire"]}" stroke-width="1.2" opacity="0.72"/>'
    ]
    for i in range(1, count + 1):
        u = i / (count + 1)
        omu = 1.0 - u
        px = omu * omu * x0 + 2 * omu * u * cx + u * u * x1
        py = omu * omu * y0 + 2 * omu * u * cy + u * u * y1
        col = colors[(i + phase_offset) % len(colors)]
        delay = ((i * 0.55 + phase_offset * 0.4) % 3.2)
        dur = 2.6 + ((i + phase_offset) % 3) * 0.7
        parts.append(
            f'<g class="twinkle" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.2f}s">'
            f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px:.1f}" y2="{py + 3.2:.1f}" stroke="{t["wire"]}" stroke-width="1"/>'
            f'<circle cx="{px:.1f}" cy="{py + 5.2:.1f}" r="5.5" fill="{col}" opacity="0.34" filter="url(#{glow_filter})"/>'
            f'<circle cx="{px:.1f}" cy="{py + 5.2:.1f}" r="2.3" fill="{col}"/>'
            f'<circle cx="{px - 0.5:.1f}" cy="{py + 4.5:.1f}" r="0.8" fill="#ffffff" opacity="0.85"/>'
            f'</g>'
        )
    return "".join(parts)


def snow_field(
    w: int,
    h: int,
    count: int,
    t: dict,
    seed: int = 42,
    center_dim_box: tuple | None = None,
) -> str:
    """Multi-depth parallax snow particles with negative delays so frame 0 looks fully populated."""
    rng = random.Random(seed)
    parts = ['<g class="snow-layer">']
    for i in range(count):
        x = rng.uniform(14, w - 14)
        layer = i % 3
        if layer == 0:
            r = rng.uniform(1.0, 1.5)
            base_op = rng.uniform(0.24, 0.40)
            dur = rng.uniform(15.0, 20.0)
            cls = "fall-slow"
        elif layer == 1:
            r = rng.uniform(1.5, 2.2)
            base_op = rng.uniform(0.40, 0.62)
            dur = rng.uniform(11.0, 15.0)
            cls = "fall-mid"
        else:
            r = rng.uniform(2.1, 2.8)
            base_op = rng.uniform(0.55, 0.80)
            dur = rng.uniform(8.5, 12.0)
            cls = "fall-fast"

        if center_dim_box is not None:
            bx0, bx1 = center_dim_box
            if bx0 <= x <= bx1:
                base_op *= 0.45

        delay = rng.uniform(0.0, dur)
        # Start y near top (-14) and animate across full height + margin via CSS keyframes
        parts.append(
            f'<circle class="{cls}" cx="{x:.1f}" cy="-10" r="{r:.2f}" '
            f'fill="{t["flake"]}" opacity="{base_op:.2f}" '
            f'style="animation-duration:{dur:.2f}s;animation-delay:-{delay:.2f}s"/>'
        )
    parts.append("</g>")
    return "".join(parts)


def starfield(
    w: int,
    max_y: int,
    count: int,
    t: dict,
    seed: int = 7,
    opacity_scale: float = 1.0,
    exclude_boxes: list[tuple[float, float, float, float]] | None = None,
) -> str:
    """Delicate twinkling winter sky stars, skipping typography bounding boxes."""
    rng = random.Random(seed)
    boxes = exclude_boxes or []
    parts = []
    placed = 0
    attempts = 0
    while placed < count and attempts < count * 8:
        attempts += 1
        x = rng.uniform(22, w - 22)
        y = rng.uniform(14, max_y)
        if any(x0 <= x <= x1 and y0 <= y <= y1 for (x0, y0, x1, y1) in boxes):
            continue
        r = rng.uniform(0.8, 1.5)
        op = rng.uniform(0.28, 0.74) * opacity_scale
        dur = rng.uniform(2.8, 5.8)
        delay = rng.uniform(0.0, dur)
        if placed % 5 == 0:
            s = r * 2.3
            parts.append(
                f'<path class="twinkle" d="M {x:.1f},{y - s:.1f} L {x + r * 0.55:.1f},{y - r * 0.55:.1f} '
                f'L {x + s:.1f},{y:.1f} L {x + r * 0.55:.1f},{y + r * 0.55:.1f} '
                f'L {x:.1f},{y + s:.1f} L {x - r * 0.55:.1f},{y + r * 0.55:.1f} '
                f'L {x - s:.1f},{y:.1f} L {x - r * 0.55:.1f},{y - r * 0.55:.1f} Z" '
                f'fill="{t["star"]}" opacity="{op:.2f}" '
                f'style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.2f}s"/>'
            )
        else:
            parts.append(
                f'<circle class="twinkle" cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" '
                f'fill="{t["star"]}" opacity="{op:.2f}" '
                f'style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.2f}s"/>'
            )
        placed += 1
    return "".join(parts)


def snow_keyframes(fall_distance: int, extra_reduced_motion: str = "") -> str:
    """CSS keyframes for smooth parallax snowfall, twinkle, spin, smoke, and reduced-motion."""
    return f"""
    .spin {{ animation: spin 32s linear infinite; }}
    .twinkle {{ animation: twinkle 3.6s ease-in-out infinite; }}
    .aurora {{ animation: aurora 12s ease-in-out infinite; }}
    .fall-slow {{ animation: fallSlow 17s linear infinite; }}
    .fall-mid {{ animation: fallMid 13s linear infinite; }}
    .fall-fast {{ animation: fallFast 10s linear infinite; }}
    .smoke1 {{ animation: smokeRise 5.6s ease-out infinite; }}
    .smoke2 {{ animation: smokeRise 5.6s ease-out -2.8s infinite; }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes twinkle {{ 0%, 100% {{ opacity: 0.95; }} 50% {{ opacity: 0.35; }} }}
    @keyframes aurora {{ 0%, 100% {{ opacity: 0.45; transform: translateX(0px); }} 50% {{ opacity: 0.72; transform: translateX(12px); }} }}
    @keyframes fallSlow {{
      0% {{ transform: translate(0px, 0px); }}
      50% {{ transform: translate(10px, {fall_distance // 2}px); }}
      100% {{ transform: translate(-4px, {fall_distance}px); }}
    }}
    @keyframes fallMid {{
      0% {{ transform: translate(0px, 0px); }}
      50% {{ transform: translate(-12px, {fall_distance // 2}px); }}
      100% {{ transform: translate(6px, {fall_distance}px); }}
    }}
    @keyframes fallFast {{
      0% {{ transform: translate(0px, 0px); }}
      50% {{ transform: translate(14px, {fall_distance // 2}px); }}
      100% {{ transform: translate(-6px, {fall_distance}px); }}
    }}
    @keyframes smokeRise {{
      0% {{ transform: translate(0px, 0px) scale(0.8); opacity: 0.42; }}
      100% {{ transform: translate(5px, -16px) scale(1.65); opacity: 0; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .spin, .twinkle, .aurora, .fall-slow, .fall-mid, .fall-fast, .smoke1, .smoke2 {{ animation: none !important; }}
      {extra_reduced_motion}
    }}
"""
