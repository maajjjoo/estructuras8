"""
ui/panels/timeline_panel.py
Scrollable phase cards + flight log.
"""

import tkinter as tk
from tkinter import ttk
from domain import PhaseNode
from ui import theme as th
from ui.panels.current_card import CurrentPhaseCard


class TimelinePanel(tk.Frame):
    """Right panel: current phase card, scrollable timeline, flight log."""

    def __init__(self, parent: tk.Widget, **kw):
        super().__init__(parent, bg=th.BG_ROOT, **kw)
        self._build()

    def _build(self) -> None:
        self.current_card = CurrentPhaseCard(self)
        self.current_card.pack(fill="x", pady=(0, 10))

        self._build_timeline_area()
        self._build_log_area()

    def _build_timeline_area(self) -> None:
        header = tk.Frame(self, bg=th.BG_ROOT)
        header.pack(fill="x", pady=(0, 6))
        tk.Frame(header, bg=th.BORDER_SUBTLE, height=1).pack(fill="x", side="bottom")
        tk.Label(header, text="LÍNEA DE TIEMPO DE LA MISIÓN",
                 bg=th.BG_ROOT, fg=th.TEXT_MUTED, font=th.FONT_BADGE).pack(side="left", pady=(0, 4))

        wrap = tk.Frame(self, bg=th.BG_ROOT)
        wrap.pack(fill="both", expand=True)

        self._canvas = tk.Canvas(wrap, bg=th.BG_ROOT, highlightthickness=0)
        vsb = ttk.Scrollbar(wrap, orient="vertical", command=self._canvas.yview)
        self._canvas.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self._canvas.pack(side="left", fill="both", expand=True)

        self._inner = tk.Frame(self._canvas, bg=th.BG_ROOT)
        self._win   = self._canvas.create_window((0, 0), window=self._inner, anchor="nw")

        self._inner.bind("<Configure>",
                         lambda _: self._canvas.configure(scrollregion=self._canvas.bbox("all")))
        self._canvas.bind("<Configure>",
                          lambda e: self._canvas.itemconfig(self._win, width=e.width))
        # Mouse wheel scroll
        self._canvas.bind_all("<MouseWheel>",
                              lambda e: self._canvas.yview_scroll(-1 * (e.delta // 120), "units"))

    def _build_log_area(self) -> None:
        header = tk.Frame(self, bg=th.BG_ROOT)
        header.pack(fill="x", pady=(10, 4))
        tk.Frame(header, bg=th.BORDER_SUBTLE, height=1).pack(fill="x", side="bottom")
        tk.Label(header, text="REGISTRO DE VUELO",
                 bg=th.BG_ROOT, fg=th.TEXT_MUTED, font=th.FONT_BADGE).pack(side="left", pady=(0, 4))

        log_outer = tk.Frame(self, bg=th.BORDER_SUBTLE, padx=1, pady=1)
        log_outer.pack(fill="x")
        log_inner = tk.Frame(log_outer, bg=th.BG_CARD)
        log_inner.pack(fill="x")

        self._log = tk.Text(log_inner, bg=th.BG_CARD, fg=th.ACCENT_SOFT,
                            font=th.FONT_MONO, height=th.LOG_HEIGHT_LINES,
                            relief="flat", state="disabled",
                            insertbackground=th.ACCENT, selectbackground=th.ACCENT_DIM)
        self._log.pack(fill="x", padx=th.LOG_INNER_PADX, pady=th.LOG_INNER_PADX)

    # ── Public API ────────────────────────────────────────────

    def render(self, phases: list[PhaseNode], current: PhaseNode | None,
               direction: str = "forward") -> None:
        for w in self._inner.winfo_children():
            w.destroy()

        if not phases:
            tk.Label(self._inner, text="No hay fases definidas.",
                     bg=th.BG_ROOT, fg=th.TEXT_DIM, font=th.FONT_BODY).pack(pady=30)
        else:
            for i, phase in enumerate(phases):
                self._draw_card(i, phase, phase is current, direction, i == len(phases) - 1)

        self.current_card.refresh(current)

    def write_log(self, entry: str) -> None:
        self._log.config(state="normal")
        self._log.insert("end", f"  > {entry}\n")
        self._log.see("end")
        self._log.config(state="disabled")

    # ── Card rendering ────────────────────────────────────────

    def _draw_card(self, index: int, phase: PhaseNode, is_current: bool,
                   direction: str, is_last: bool) -> None:
        border_color = th.ACCENT if is_current else th.RISK_BORDER[phase.risk_level]

        outer = tk.Frame(self._inner, bg=border_color, padx=2, pady=2)
        outer.pack(fill="x", padx=th.CARD_PADX, pady=4)

        card_bg = th.STATUS_BG[phase.status]
        card = tk.Frame(outer, bg=card_bg, padx=14, pady=12)
        card.pack(fill="x")

        self._draw_header_row(card, index, phase, is_current, card_bg)
        self._draw_meta_row(card, phase, card_bg)

        if phase.notes:
            tk.Label(card, text=f"📋  {phase.notes}", bg=card_bg,
                     fg=th.TEXT_MUTED, font=th.FONT_SMALL,
                     wraplength=th.CARD_WRAP_NOTES, justify="left").pack(anchor="w", pady=(8, 0))

        if not is_last:
            connector = "▼" if direction == "forward" else "▲"
            tk.Label(self._inner, text=connector, bg=th.BG_ROOT,
                     fg=th.BORDER_SUBTLE, font=th.FONT_SMALL).pack()

    def _draw_header_row(self, card: tk.Frame, index: int, phase: PhaseNode,
                         is_current: bool, bg: str) -> None:
        row = tk.Frame(card, bg=bg)
        row.pack(fill="x")

        # Index bubble
        idx_bg = th.ACCENT_DIM if is_current else th.BG_BADGE
        idx_fg = th.ACCENT if is_current else th.TEXT_MUTED
        idx_frame = tk.Frame(row, bg=idx_bg, padx=6, pady=2)
        idx_frame.pack(side="left", padx=(0, 10))
        tk.Label(idx_frame, text=f"{index + 1:02d}", bg=idx_bg,
                 fg=idx_fg, font=th.FONT_BADGE).pack()

        # Phase name
        tk.Label(row, text=phase.name, bg=bg,
                 fg=th.ACCENT if is_current else th.TEXT_BRIGHT,
                 font=th.FONT_HEAD).pack(side="left")

        # Active badge
        if is_current:
            badge = tk.Frame(row, bg=th.ACCENT, padx=8, pady=2)
            badge.pack(side="right")
            tk.Label(badge, text="◀  ACTIVA", bg=th.ACCENT,
                     fg=th.BG_ROOT, font=th.FONT_BADGE).pack()

    def _draw_meta_row(self, card: tk.Frame, phase: PhaseNode, bg: str) -> None:
        row = tk.Frame(card, bg=bg)
        row.pack(fill="x", pady=(8, 0))

        # Status pill
        s_color = th.STATUS_COLORS[phase.status]
        s_bg    = th.STATUS_BG[phase.status]
        s_pill  = tk.Frame(row, bg=s_bg, padx=8, pady=3)
        s_pill.pack(side="left", padx=(0, 8))
        tk.Label(s_pill,
                 text=f"{th.STATUS_ICONS[phase.status]}  {th.STATUS_LABELS[phase.status]}",
                 bg=s_bg, fg=s_color, font=th.FONT_BADGE).pack()

        # Duration pill
        d_pill = tk.Frame(row, bg=th.BG_BADGE, padx=8, pady=3)
        d_pill.pack(side="left", padx=(0, 8))
        tk.Label(d_pill, text=f"⏱  {phase.duration_minutes} min",
                 bg=th.BG_BADGE, fg=th.TEXT_MUTED, font=th.FONT_BADGE).pack()

        # Risk pill
        r_color = th.RISK_COLORS[phase.risk_level]
        r_bg    = th.RISK_BG[phase.risk_level]
        r_pill  = tk.Frame(row, bg=r_bg, padx=8, pady=3)
        r_pill.pack(side="left")
        tk.Label(r_pill, text=f"⚠  {th.RISK_LABELS[phase.risk_level]}",
                 bg=r_bg, fg=r_color, font=th.FONT_BADGE).pack()
