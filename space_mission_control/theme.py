"""
theme.py
Centralized UI theme constants for the Mission Control Center.
"""

from phase_node import PhaseStatus, RiskLevel

# ── Color palette ──────────────────────────────────────────────────────────────
BG_ROOT      = "#060a10"       # deep space black
BG_SIDEBAR   = "#0d1117"       # sidebar background
BG_PANEL     = "#111827"       # card / panel background
BG_CARD      = "#1a2235"       # inner card
BG_INPUT     = "#0d1525"       # input field background
BG_HEADER    = "#080e18"       # top header bar

ACCENT        = "#00d4ff"      # electric cyan — primary highlight
ACCENT_SOFT   = "#0099bb"      # dimmed cyan for hover
ACCENT_GLOW   = "#00aacc"

COLOR_RED     = "#ff4757"
COLOR_RED_DIM = "#7f2330"
COLOR_ORANGE  = "#ffa502"
COLOR_GREEN   = "#2ed573"
COLOR_GREEN_DIM = "#1a6640"
COLOR_YELLOW  = "#ffd32a"
COLOR_PURPLE  = "#a55eea"

BORDER_SUBTLE = "#1e2d40"      # card border default
BORDER_ACTIVE = ACCENT         # card border when active

TEXT          = "#cdd6f4"      # main text
TEXT_DIM      = "#4a5568"      # muted labels
TEXT_MUTED    = "#718096"      # secondary info
TEXT_BRIGHT   = "#ffffff"

# ── Semantic color maps ────────────────────────────────────────────────────────
STATUS_COLORS: dict[PhaseStatus, str] = {
    PhaseStatus.PENDING:     TEXT_DIM,
    PhaseStatus.IN_PROGRESS: COLOR_YELLOW,
    PhaseStatus.COMPLETED:   COLOR_GREEN,
    PhaseStatus.ABORTED:     COLOR_RED,
}

STATUS_BG: dict[PhaseStatus, str] = {
    PhaseStatus.PENDING:     "#1a1f2e",
    PhaseStatus.IN_PROGRESS: "#2a2200",
    PhaseStatus.COMPLETED:   "#0a2a1a",
    PhaseStatus.ABORTED:     "#2a0a0a",
}

RISK_COLORS: dict[RiskLevel, str] = {
    RiskLevel.LOW:      COLOR_GREEN,
    RiskLevel.MEDIUM:   COLOR_ORANGE,
    RiskLevel.CRITICAL: COLOR_RED,
}

RISK_BORDER: dict[RiskLevel, str] = {
    RiskLevel.LOW:      COLOR_GREEN_DIM,
    RiskLevel.MEDIUM:   "#7a4f00",
    RiskLevel.CRITICAL: COLOR_RED_DIM,
}

# ── Fonts ──────────────────────────────────────────────────────────────────────
FONT_TITLE    = ("Segoe UI", 16, "bold")
FONT_SUBTITLE = ("Segoe UI", 9)
FONT_HEAD     = ("Segoe UI", 10, "bold")
FONT_BODY     = ("Segoe UI", 10)
FONT_SMALL    = ("Segoe UI", 9)
FONT_TINY     = ("Segoe UI", 8)
FONT_MONO     = ("Consolas", 9)
FONT_PHASE    = ("Segoe UI", 13, "bold")
FONT_BADGE    = ("Segoe UI", 8, "bold")

# ── Risk / Status label maps (Spanish UI) ─────────────────────────────────────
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
