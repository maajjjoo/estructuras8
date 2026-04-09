"""
ui/theme.py
All colors, fonts, and display-label mappings for the UI.
No logic — pure constants.
"""

from domain import PhaseStatus, RiskLevel

# ── Palette ───────────────────────────────────────────────────
BG_ROOT         = "#060a10"
BG_SIDEBAR      = "#0a0f1a"
BG_PANEL        = "#0f1923"
BG_CARD         = "#131e2e"
BG_CARD_HOVER   = "#1a2840"
BG_INPUT        = "#0a1220"
BG_HEADER       = "#060c16"
BG_BADGE        = "#0d1a2a"

ACCENT          = "#00d4ff"
ACCENT_SOFT     = "#0099bb"
ACCENT_DIM      = "#004d66"

COLOR_RED       = "#ff4757"
COLOR_RED_DIM   = "#5c1a22"
COLOR_ORANGE    = "#ffa502"
COLOR_ORANGE_DIM= "#4a3000"
COLOR_GREEN     = "#2ed573"
COLOR_GREEN_DIM = "#0d3320"
COLOR_YELLOW    = "#ffd32a"
COLOR_YELLOW_DIM= "#3a2e00"
COLOR_PURPLE    = "#a55eea"

BORDER_SUBTLE   = "#1a2840"
BORDER_ACCENT   = ACCENT

TEXT            = "#c9d1e0"
TEXT_DIM        = "#3d5166"
TEXT_MUTED      = "#607080"
TEXT_BRIGHT     = "#eaf0ff"

# ── Semantic maps ─────────────────────────────────────────────
STATUS_COLORS: dict[PhaseStatus, str] = {
    PhaseStatus.PENDING:     TEXT_DIM,
    PhaseStatus.IN_PROGRESS: COLOR_YELLOW,
    PhaseStatus.COMPLETED:   COLOR_GREEN,
    PhaseStatus.ABORTED:     COLOR_RED,
}

STATUS_BG: dict[PhaseStatus, str] = {
    PhaseStatus.PENDING:     BG_CARD,
    PhaseStatus.IN_PROGRESS: COLOR_YELLOW_DIM,
    PhaseStatus.COMPLETED:   COLOR_GREEN_DIM,
    PhaseStatus.ABORTED:     COLOR_RED_DIM,
}

RISK_COLORS: dict[RiskLevel, str] = {
    RiskLevel.LOW:      COLOR_GREEN,
    RiskLevel.MEDIUM:   COLOR_ORANGE,
    RiskLevel.CRITICAL: COLOR_RED,
}

RISK_BG: dict[RiskLevel, str] = {
    RiskLevel.LOW:      COLOR_GREEN_DIM,
    RiskLevel.MEDIUM:   COLOR_ORANGE_DIM,
    RiskLevel.CRITICAL: COLOR_RED_DIM,
}

RISK_BORDER: dict[RiskLevel, str] = {
    RiskLevel.LOW:      COLOR_GREEN_DIM,
    RiskLevel.MEDIUM:   COLOR_ORANGE_DIM,
    RiskLevel.CRITICAL: COLOR_RED_DIM,
}

# ── Fonts ─────────────────────────────────────────────────────
FONT_TITLE      = ("Segoe UI", 15, "bold")
FONT_HEAD       = ("Segoe UI", 10, "bold")
FONT_BODY       = ("Segoe UI", 10)
FONT_SMALL      = ("Segoe UI", 9)
FONT_TINY       = ("Segoe UI", 8)
FONT_MONO       = ("Consolas", 9)
FONT_PHASE      = ("Segoe UI", 14, "bold")
FONT_BADGE      = ("Segoe UI", 8, "bold")
FONT_STAT_VAL   = ("Segoe UI", 11, "bold")
FONT_STAT_LBL   = ("Segoe UI", 7)

# ── Button colors ─────────────────────────────────────────────
COLOR_BTN_NAV       = "#0f1e30"
COLOR_BTN_NAV_HOVER = "#1a2e45"
COLOR_BTN_VIEW      = "#080e18"
COLOR_BTN_REMOVE    = "#1a1a2a"

# ── Layout constants ──────────────────────────────────────────
WINDOW_SIZE         = "1220x800"
SIDEBAR_WIDTH       = 350
LOG_HEIGHT_LINES    = 5
CARD_WRAP_NOTES     = 500
CURRENT_CARD_WRAP   = 600
CARD_PADX           = 6
LOG_INNER_PADX      = 8

# ── Spanish display labels ────────────────────────────────────
RISK_LABEL_MAP: dict[str, RiskLevel] = {
    "BAJO":    RiskLevel.LOW,
    "MEDIO":   RiskLevel.MEDIUM,
    "CRÍTICO": RiskLevel.CRITICAL,
}
RISK_OPTIONS: list[str] = list(RISK_LABEL_MAP.keys())

STATUS_LABELS: dict[PhaseStatus, str] = {
    PhaseStatus.PENDING:     "PENDIENTE",
    PhaseStatus.IN_PROGRESS: "EN PROGRESO",
    PhaseStatus.COMPLETED:   "COMPLETADA",
    PhaseStatus.ABORTED:     "ABORTADA",
}

RISK_LABELS: dict[RiskLevel, str] = {
    RiskLevel.LOW:      "BAJO",
    RiskLevel.MEDIUM:   "MEDIO",
    RiskLevel.CRITICAL: "CRÍTICO",
}

STATUS_ICONS: dict[PhaseStatus, str] = {
    PhaseStatus.PENDING:     "○",
    PhaseStatus.IN_PROGRESS: "◉",
    PhaseStatus.COMPLETED:   "✓",
    PhaseStatus.ABORTED:     "✕",
}
