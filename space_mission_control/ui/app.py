"""
ui/app.py
Root window. Wires the domain (Mission) to the two UI panels.
Contains no widget-building logic — only orchestration.
"""

import tkinter as tk
from tkinter import messagebox

from domain import Mission, RiskLevel
from ui import theme as th
from ui.widgets import StatBadge
from ui.panels import ControlPanel, TimelinePanel


class ControlCenterApp(tk.Tk):
    """
    Main application window.
    Owns the Mission instance and passes callbacks to ControlPanel.
    Delegates all rendering to TimelinePanel.
    """

    def __init__(self):
        super().__init__()
        self.title("Centro de Control de Misión NASA")
        self.geometry(th.WINDOW_SIZE)
        self.resizable(False, False)
        self.configure(bg=th.BG_ROOT)

        self._mission: Mission | None = None

        self._build_header()
        self._build_body()
        self._build_statusbar()

    # ── Layout ────────────────────────────────────────────────

    def _build_header(self) -> None:
        bar = tk.Frame(self, bg=th.BG_HEADER)
        bar.pack(fill="x")

        # Top accent line
        tk.Frame(bar, bg=th.ACCENT, height=2).pack(fill="x")

        content = tk.Frame(bar, bg=th.BG_HEADER, pady=12)
        content.pack(fill="x")

        # Title
        title_frame = tk.Frame(content, bg=th.BG_HEADER)
        title_frame.pack(side="left", padx=20)
        tk.Label(title_frame, text="🚀", bg=th.BG_HEADER,
                 fg=th.ACCENT, font=("Segoe UI", 20)).pack(side="left", padx=(0, 10))
        title_text = tk.Frame(title_frame, bg=th.BG_HEADER)
        title_text.pack(side="left")
        tk.Label(title_text, text="CENTRO DE CONTROL DE MISIÓN",
                 bg=th.BG_HEADER, fg=th.TEXT_BRIGHT, font=th.FONT_TITLE).pack(anchor="w")
        tk.Label(title_text, text="NASA  ·  Sistema de Gestión de Fases",
                 bg=th.BG_HEADER, fg=th.TEXT_DIM, font=th.FONT_TINY).pack(anchor="w")

        # Stats badges
        stats = tk.Frame(content, bg=th.BG_HEADER)
        stats.pack(side="right", padx=20)

        self._stat_mission  = StatBadge(stats, "MISIÓN")
        self._stat_phases   = StatBadge(stats, "FASES")
        self._stat_duration = StatBadge(stats, "DURACIÓN")
        self._stat_status   = StatBadge(stats, "ESTADO")

        for badge in (self._stat_mission, self._stat_phases,
                      self._stat_duration, self._stat_status):
            badge.pack(side="left", padx=4)

        # Bottom border
        tk.Frame(bar, bg=th.BORDER_SUBTLE, height=1).pack(fill="x")

    def _build_body(self) -> None:
        body = tk.Frame(self, bg=th.BG_ROOT)
        body.pack(fill="both", expand=True)

        self._ctrl = ControlPanel(body, callbacks=self._make_callbacks(),
                                  width=th.SIDEBAR_WIDTH)
        self._ctrl.pack(side="left", fill="y")
        self._ctrl.pack_propagate(False)

        tk.Frame(body, bg=th.BORDER_SUBTLE, width=1).pack(side="left", fill="y")

        self._timeline = TimelinePanel(body)
        self._timeline.pack(side="left", fill="both", expand=True, padx=16, pady=12)

    def _build_statusbar(self) -> None:
        bar = tk.Frame(self, bg=th.BG_HEADER, pady=5)
        bar.pack(fill="x", side="bottom")
        tk.Frame(bar, bg=th.BORDER_SUBTLE, height=1).pack(fill="x", side="top")

        inner = tk.Frame(bar, bg=th.BG_HEADER)
        inner.pack(fill="x", padx=12, pady=3)

        tk.Label(inner, text="●", bg=th.BG_HEADER,
                 fg=th.ACCENT_DIM, font=th.FONT_TINY).pack(side="left", padx=(0, 6))
        self._status_var = tk.StringVar(
            value="Sistema listo. Inicialice una misión para comenzar.")
        tk.Label(inner, textvariable=self._status_var,
                 bg=th.BG_HEADER, fg=th.TEXT_MUTED, font=th.FONT_SMALL).pack(side="left")

    # ── Callback factory ──────────────────────────────────────

    def _make_callbacks(self) -> dict:
        return {
            "init_mission":       self._on_init_mission,
            "launch":             self._on_launch,
            "abort":              self._on_abort,
            "add_phase":          self._on_add_phase,
            "insert_contingency": self._on_insert_contingency,
            "remove_phase":       self._on_remove_phase,
            "advance":            self._on_advance,
            "rollback":           self._on_rollback,
            "view_forward":       self._on_view_forward,
            "view_backward":      self._on_view_backward,
        }

    # ── Rendering helpers ─────────────────────────────────────

    def _refresh(self, phases=None, direction: str = "forward") -> None:
        if self._mission is None:
            return
        phases = phases if phases is not None else self._mission.all_phases_forward()
        self._timeline.render(phases, self._mission.current_phase(), direction)
        self._update_header_stats()

    def _update_header_stats(self) -> None:
        if self._mission is None:
            return
        self._stat_mission.set(self._mission.mission_name[:14])
        self._stat_phases.set(str(self._mission.phase_count()))
        self._stat_duration.set(f"{self._mission.total_duration()} min")
        status = "ACTIVA" if self._mission.is_active else "EN ESPERA"
        self._stat_status.set(status)

    def _log(self, entry: str) -> None:
        self._timeline.write_log(entry)

    def _status(self, msg: str) -> None:
        self._status_var.set(msg)

    # ── Guards ────────────────────────────────────────────────

    def _require_mission(self) -> bool:
        if self._mission is None:
            messagebox.showinfo("Sin misión", "Inicialice una misión primero.")
            return False
        return True

    def _require_active(self) -> bool:
        if not self._require_mission():
            return False
        if not self._mission.is_active:
            messagebox.showinfo("Misión inactiva", "Lance la misión antes de navegar.")
            return False
        return True

    # ── Mission callbacks ─────────────────────────────────────

    def _on_init_mission(self, name: str, cdr: str) -> None:
        try:
            self._mission = Mission(name, cdr)
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return
        self._refresh()
        self._status(f"Misión '{name}' inicializada. Agregue fases y luego lance.")
        self._log(f"Misión '{name}' inicializada. Comandante: {cdr}")

    def _on_launch(self) -> None:
        if not self._require_mission(): return
        try:
            self._mission.launch()
        except RuntimeError as e:
            messagebox.showerror("No se puede lanzar", str(e))
            return
        self._refresh()
        self._status("Misión lanzada. 🚀")
        self._log(self._mission.last_log_entry() or "")

    def _on_abort(self) -> None:
        if not self._require_mission(): return
        self._mission.abort_mission()
        self._refresh()
        self._status("⚠ MISIÓN ABORTADA.")
        self._log("MISIÓN ABORTADA por el controlador de vuelo.")

    def _on_add_phase(self, name: str, dur: int, risk: RiskLevel, notes: str) -> None:
        if not self._require_mission(): return
        try:
            self._mission.add_phase(name, dur, risk, notes)
        except (ValueError, TypeError) as e:
            messagebox.showerror("Error", str(e))
            return
        self._refresh()
        self._status(f"Fase '{name}' agregada.")
        self._log(self._mission.last_log_entry() or "")

    def _on_insert_contingency(self, after: str, name: str,
                                dur: int, risk: RiskLevel, notes: str) -> None:
        if not self._require_mission(): return
        try:
            self._mission.insert_contingency(after, name, dur, risk, notes)
        except ValueError as e:
            messagebox.showerror("Fase no encontrada", str(e))
            return
        self._refresh()
        self._status(f"Contingencia '{name}' insertada después de '{after}'.")
        self._log(self._mission.last_log_entry() or "")

    def _on_remove_phase(self, name: str) -> None:
        if not self._require_mission(): return
        try:
            self._mission.remove_phase(name)
        except ValueError as e:
            messagebox.showerror("Fase no encontrada", str(e))
            return
        self._refresh()
        self._status(f"Fase '{name}' eliminada.")
        self._log(self._mission.last_log_entry() or "")

    def _on_advance(self) -> None:
        if not self._require_active(): return
        prev = self._mission.current_phase()
        prev_name = prev.name if prev else "—"
        self._mission.advance_phase()
        cur = self._mission.current_phase()
        self._refresh()
        for entry in self._mission.get_log()[-2:]:
            self._log(entry)
        self._status(f"Avanzado: '{prev_name}' → '{cur.name if cur else 'FIN'}'")

    def _on_rollback(self) -> None:
        if not self._require_active(): return
        self._mission.rollback_phase()
        cur = self._mission.current_phase()
        self._refresh()
        self._log(self._mission.last_log_entry() or "")
        self._status(f"Retrocedido a: '{cur.name if cur else '—'}'")

    def _on_view_forward(self) -> None:
        if not self._require_mission(): return
        self._refresh(self._mission.all_phases_forward(), "forward")
        self._status("Viendo línea de tiempo: hacia adelante ▼")

    def _on_view_backward(self) -> None:
        if not self._require_mission(): return
        self._refresh(self._mission.all_phases_backward(), "backward")
        self._status("Viendo línea de tiempo: hacia atrás ▲")
