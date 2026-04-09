"""
ui/panels/current_card.py
Prominent card showing the currently active mission phase.
"""

import tkinter as tk
from domain import PhaseNode
from ui import theme as th


class CurrentPhaseCard(tk.Frame):
    """Highlighted card at the top of the right panel for the active phase."""

    def __init__(self, parent: tk.Widget, **kw):
        super().__init__(parent, bg=th.BG_PANEL, **kw)
        self._build()

    def _build(self) -> None:
        # Top accent line
        tk.Frame(self, bg=th.ACCENT, height=2).pack(fill="x")

        body = tk.Frame(self, bg=th.BG_PANEL, padx=18, pady=14)
        body.pack(fill="x")

        # Label row
        top = tk.Frame(body, bg=th.BG_PANEL)
        top.pack(fill="x")
        tk.Label(top, text="FASE ACTUAL EN PROGRESO",
                 bg=th.BG_PANEL, fg=th.TEXT_DIM, font=th.FONT_TINY).pack(side="left")
        self._status_badge = tk.Label(top, text="", bg=th.BG_PANEL,
                                      fg=th.TEXT_DIM, font=th.FONT_BADGE)
        self._status_badge.pack(side="right")

        # Phase name
        self._name = tk.Label(body, text="Sin fase activa", bg=th.BG_PANEL,
                              fg=th.ACCENT, font=th.FONT_PHASE)
        self._name.pack(anchor="w", pady=(4, 8))

        # Meta pills row
        pills = tk.Frame(body, bg=th.BG_PANEL)
        pills.pack(anchor="w")

        self._pill_duration = self._make_pill(pills, "⏱", "—")
        self._pill_duration.pack(side="left", padx=(0, 8))

        self._pill_risk = self._make_pill(pills, "⚠", "—")
        self._pill_risk.pack(side="left", padx=(0, 8))

        # Notes
        self._notes = tk.Label(body, text="", bg=th.BG_PANEL, fg=th.TEXT_MUTED,
                               font=th.FONT_SMALL, wraplength=th.CURRENT_CARD_WRAP,
                               justify="left")
        self._notes.pack(anchor="w", pady=(8, 0))

    def _make_pill(self, parent: tk.Widget, icon: str, value: str) -> tk.Frame:
        pill = tk.Frame(parent, bg=th.BG_BADGE, padx=10, pady=4)
        self._pill_icon  = tk.Label(pill, text=icon, bg=th.BG_BADGE,
                                    fg=th.TEXT_MUTED, font=th.FONT_SMALL)
        self._pill_icon.pack(side="left", padx=(0, 4))
        lbl = tk.Label(pill, text=value, bg=th.BG_BADGE,
                       fg=th.TEXT, font=th.FONT_SMALL)
        lbl.pack(side="left")
        pill._value_label = lbl
        return pill

    def refresh(self, phase: PhaseNode | None) -> None:
        if phase is None:
            self._name.config(text="Sin fase activa", fg=th.TEXT_DIM)
            self._status_badge.config(text="")
            self._pill_duration._value_label.config(text="—")
            self._pill_risk._value_label.config(text="—", fg=th.TEXT)
            self._notes.config(text="")
            return

        status_color = th.STATUS_COLORS[phase.status]
        self._name.config(text=phase.name, fg=th.ACCENT)
        self._status_badge.config(
            text=f"  {th.STATUS_ICONS[phase.status]}  {th.STATUS_LABELS[phase.status]}  ",
            fg=status_color,
            bg=th.STATUS_BG[phase.status],
        )
        self._pill_duration._value_label.config(text=f"{phase.duration_minutes} min")
        self._pill_risk._value_label.config(
            text=th.RISK_LABELS[phase.risk_level],
            fg=th.RISK_COLORS[phase.risk_level],
        )
        self._notes.config(text=f"📋  {phase.notes}" if phase.notes else "")
