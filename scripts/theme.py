"""Shared winter theme palettes, typography, and seasonal helpers for profile SVGs."""
import datetime as dt

W = 860
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, Ubuntu, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": {
        "sky_top": "#060e1a",
        "sky_mid": "#0a1829",
        "sky_bot": "#0f2334",
        "bg1": "#0a1524",
        "bg2": "#102336",
        "card": "#122336",
        "card_alt": "#162b40",
        "stroke": "#24415c",
        "frost_edge": "#7dd3fc",
        "text": "#f1f6fc",
        "muted": "#92adc7",
        "subtle": "#63809e",
        "ice": "#7dd3fc",
        "ice_deep": "#38bdf8",
        "gold": "#f6c85f",
        "gold_warm": "#f59e0b",
        "pine_mint": "#6ee7b7",
        "berry": "#f47174",
        "aurora1": "#38bdf8",
        "aurora2": "#34d399",
        "aurora3": "#a78bfa",
        "mountain_far": "#122a42",
        "mountain_near": "#0e2236",
        "pine_back": "#143744",
        "pine_mid": "#184750",
        "pine_front": "#1d575b",
        "pine_rim": "#3e7d87",
        "snow_cap": "#cfe4f7",
        "snow_shade": "#87b0d1",
        "snow_ground1": "#d9ebf9",
        "snow_ground2": "#b4d2ea",
        "cabin_wall": "#182c3f",
        "cabin_roof": "#edf6fe",
        "cabin_roof_stroke": "none",
        "window_glow": "#ffd97d",
        "window_halo": "#f6b846",
        "smoke": "#b8d4ea",
        "flake": "#e6f4ff",
        "flake_core": "#f6c85f",
        "wire": "#395c7c",
        "bar_track": "#183148",
        "bar_top": "#7dd3fc",
        "bar_bot": "#1e6596",
        "bar_peak_top": "#fde08d",
        "bar_peak_bot": "#d98916",
        "pill_bg": "#0e2236",
        "pill_stroke": "#2c5273",
        "star": "#e2f1ff",
        "divider_line": "#4d7ca3",
        "lang_dot_stroke": "rgba(255,255,255,0.14)",
    },
    "light": {
        "sky_top": "#d8ecfd",
        "sky_mid": "#eaf4fe",
        "sky_bot": "#f8fafd",
        "bg1": "#f1f7fd",
        "bg2": "#f8fafc",
        "card": "#ffffff",
        "card_alt": "#f5fafe",
        "stroke": "#cde0ef",
        "frost_edge": "#ffffff",
        "text": "#132336",
        "muted": "#4f6880",
        "subtle": "#7b95ae",
        "ice": "#0369a1",
        "ice_deep": "#075985",
        "gold": "#a16207",
        "gold_warm": "#b45309",
        "pine_mint": "#137d57",
        "berry": "#d94857",
        "aurora1": "#7dd3fc",
        "aurora2": "#6ee7b7",
        "aurora3": "#c4b5fd",
        "mountain_far": "#c2dcf0",
        "mountain_near": "#a8cae3",
        "pine_back": "#48758a",
        "pine_mid": "#2f6170",
        "pine_front": "#1e4b58",
        "pine_rim": "#6c9ab0",
        "snow_cap": "#ffffff",
        "snow_shade": "#d2e7f7",
        "snow_ground1": "#ffffff",
        "snow_ground2": "#dcecf9",
        "cabin_wall": "#345269",
        "cabin_roof": "#ffffff",
        "cabin_roof_stroke": "#8eb4d2",
        "window_glow": "#f6b93b",
        "window_halo": "#f59e0b",
        "smoke": "#89a8c4",
        "flake": "#589ac7",
        "flake_core": "#cf8b04",
        "wire": "#7ca0be",
        "bar_track": "#e4eff8",
        "bar_top": "#38bdf8",
        "bar_bot": "#0284c7",
        "bar_peak_top": "#f6bc33",
        "bar_peak_bot": "#c97b04",
        "pill_bg": "#ffffff",
        "pill_stroke": "#bdd6ea",
        "star": "#6ea8d3",
        "divider_line": "#7da9cc",
        "lang_dot_stroke": "rgba(19,35,54,0.12)",
    },
}

# Calibrate raw GitHub language colors so every legend dot has crisp contrast.
LANG_COLOR_OVERRIDES = {
    "dark": {
        "Lua": "#6c9bff",
        "Java": "#e09145",
        "Python": "#5599d6",
        "C": "#8fa3b8",
        "Shell": "#89e051",
    },
    "light": {
        "Lua": "#2a56c6",
        "JavaScript": "#cca800",
        "Java": "#b86b15",
        "C++": "#e03a6c",
    },
}


def calibrate_lang_color(name: str, raw_color: str, theme: str) -> str:
    return LANG_COLOR_OVERRIDES.get(theme, {}).get(name, raw_color or "#8b949e")


def seasonal_label(today: dt.date) -> str:
    """Return a clean seasonal label that auto-updates daily and never goes stale."""
    if today.month == 12:
        if today.day == 25:
            return f"MERRY CHRISTMAS · {today.year}"
        if today.day == 31:
            return f"NEW YEAR'S EVE · {today.year + 1}"
        if today.day >= 26:
            days = (dt.date(today.year + 1, 1, 1) - today).days
            unit = "DAY" if days == 1 else "DAYS"
            return f"{days} {unit} TO {today.year + 1} · WINTER WOODS"
        return f"WINTER {today.year} · CHAMOMILE WOODS"
    if today.month == 1 and today.day <= 7:
        return f"HAPPY {today.year} · WINTER WOODS"
    if today.month in (1, 2):
        return f"WINTER {today.year} · CHAMOMILE WOODS"
    return "CHAMOMILE WOODS · WINTER EDITION"


def seasonal_short(today: dt.date) -> str:
    """Short badge variant for the telemetry dashboard header."""
    if today.month == 12:
        if today.day == 25:
            return "Merry Christmas"
        if today.day == 31:
            return f"Hello {today.year + 1}"
        if today.day >= 26:
            days = (dt.date(today.year + 1, 1, 1) - today).days
            return f"{days}d to {today.year + 1}"
        return f"Winter {today.year}"
    if today.month == 1 and today.day <= 7:
        return f"Happy {today.year}"
    if today.month in (1, 2):
        return f"Winter {today.year}"
    return "Winter Edition"
