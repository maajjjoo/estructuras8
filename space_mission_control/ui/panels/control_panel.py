"""
ui/panels/control_panel.py
Left sidebar: all forms and action buttons.
Communicates with the app via callbacks — no direct mission access.
"""

import tkinter as tk
from tkinter import messagebox
from ui import theme as th
from ui.widgets import Field, DropField, ActionButton, SectionHeader, Divider
from domain import RiskLevel


class ControlPanel(tk.Frame):
    """
    Left sidebar containing all user input forms and action buttons.
    Calls are delegated to the app via the `callbacks` dict.
    """

    def __init__(self, parent: tk.Widget, callbacks: dict, **kw):
        super().__init__(parent, bg=th.BG_SIDEBAR, **kw)
        self._cb = callbacks
        self._build()

    def _build(self) -> None:
        inner = tk.Frame(self, bg=th.BG_SIDEBAR)
        inner.pack(fill="both", expand=True, padx=14, pady=14)

        self._build_mission_section(inner)
        Divider(inner).pack(fill="x", pady=10)
        self._build_phase_section(inner)
        Divider(inner).pack(fill="x", pady=10)
        self._build_contingency_section(inner)
        Divider(inner).pack(fill="x", pady=10)
        self._build_navigation_section(inner)

    # ── Section builders ──────────────────────────────────────

    def _build_mission_section(self, parent: tk.Frame) -> None:
        SectionHeader(parent, "CONFIGURACIÓN DE MISIÓN").pack(fill="x", pady=(0, 6))

        self._f_mission   = Field(parent, "Nombre de la misión")
        self._f_mission.pack(fill="x", pady=2)

        self._f_commander = Field(parent, "Comandante")
        self._f_commander.pack(fill="x", pady=2)

        row = tk.Frame(parent, bg=th.BG_SIDEBAR)
        row.pack(fill="x", pady=(6, 2))
        ActionButton(row, "INICIALIZAR", self._on_init,
                     color=th.ACCENT, fg=th.BG_ROOT).pack(side="left", expand=True, fill="x", padx=(0, 3))
        ActionButton(row, "LANZAR 🚀", self._on_launch,
                     color=th.COLOR_GREEN, fg=th.BG_ROOT).pack(side="left", expand=True, fill="x")

        ActionButton(parent, "⚠  ABORTAR MISIÓN", self._on_abort,
                     color=th.COLOR_RED, fg=th.TEXT_BRIGHT).pack(fill="x", pady=(2, 0))

    def _build_phase_section(self, parent: tk.Frame) -> None:
        SectionHeader(parent, "DETALLES DE FASE").pack(fill="x", pady=(0, 6))

        self._f_name     = Field(parent, "Nombre de la fase")
        self._f_name.pack(fill="x", pady=2)

        self._f_duration = Field(parent, "Duración (minutos)")
        self._f_duration.pack(fill="x", pady=2)

        self._f_risk = DropField(parent, "Nivel de riesgo", th.RISK_OPTIONS)
        self._f_risk.pack(fill="x", pady=2)

        self._f_notes = Field(parent, "Notas del controlador (opcional)")
        self._f_notes.pack(fill="x", pady=2)

        ActionButton(parent, "+ AGREGAR FASE", self._on_add_phase,
                     color=th.ACCENT, fg=th.BG_ROOT).pack(fill="x", pady=(6, 0))

    def _build_contingency_section(self, parent: tk.Frame) -> None:
        SectionHeader(parent, "CONTINGENCIA / ELIMINAR").pack(fill="x", pady=(0, 6))

        self._f_after = Field(parent, "Insertar después de (nombre exacto)")
        self._f_after.pack(fill="x", pady=2)
        ActionButton(parent, "⚡ INSERTAR CONTINGENCIA", self._on_contingency,
                     color=th.COLOR_ORANGE, fg=th.BG_ROOT).pack(fill="x", pady=(4, 6))

        self._f_remove = Field(parent, "Eliminar fase (nombre exacto)")
        self._f_remove.pack(fill="x", pady=2)
        ActionButton(parent, "✕  ELIMINAR FASE", self._on_remove,
                     color=th.COLOR_BTN_REMOVE, fg=th.TEXT_MUTED).pack(fill="x", pady=(4, 0))

    def _build_navigation_section(self, parent: tk.Frame) -> None:
        SectionHeader(parent, "NAVEGACIÓN").pack(fill="x", pady=(0, 6))

        nav = tk.Frame(parent, bg=th.BG_SIDEBAR)
        nav.pack(fill="x", pady=4)
        ActionButton(nav, "◀◀  RETROCEDER", self._on_rollback,
                     color=th.COLOR_BTN_NAV, fg=th.TEXT, hover=th.COLOR_BTN_NAV_HOVER).pack(
            side="left", expand=True, fill="x", padx=(0, 3))
        ActionButton(nav, "AVANZAR  ▶▶", self._on_advance,
                     color=th.COLOR_BTN_NAV, fg=th.TEXT, hover=th.COLOR_BTN_NAV_HOVER).pack(
            side="left", expand=True, fill="x")

        view = tk.Frame(parent, bg=th.BG_SIDEBAR)
        view.pack(fill="x", pady=2)
        ActionButton(view, "▼ VER ADELANTE", self._on_view_fwd,
                     color=th.COLOR_BTN_VIEW, fg=th.ACCENT, hover=th.COLOR_BTN_NAV).pack(
            side="left", expand=True, fill="x", padx=(0, 3))
        ActionButton(view, "▲ VER ATRÁS", self._on_view_bwd,
                     color=th.COLOR_BTN_VIEW, fg=th.ACCENT, hover=th.COLOR_BTN_NAV).pack(
            side="left", expand=True, fill="x")

    # ── Input helpers ─────────────────────────────────────────

    def _read_duration(self) -> int | None:
        raw = self._f_duration.get()
        if not raw.isdigit() or int(raw) <= 0:
            messagebox.showerror("Duración inválida",
                                 "La duración debe ser un número entero positivo (ej: 45).")
            return None
        return int(raw)

    def _read_risk(self) -> RiskLevel:
        return th.RISK_LABEL_MAP[self._f_risk.get()]

    def _clear_phase_fields(self) -> None:
        self._f_name.clear()
        self._f_duration.clear()
        self._f_notes.clear()

    # ── Button handlers — delegate to app callbacks ───────────

    def _on_init(self) -> None:
        name = self._f_mission.get()
        cdr  = self._f_commander.get()
        if not name or not cdr:
            messagebox.showwarning("Datos incompletos",
                                   "Ingrese el nombre de la misión y el comandante.")
            return
        self._f_mission.clear()
        self._f_commander.clear()
        self._cb["init_mission"](name, cdr)

    def _on_launch(self) -> None:
        self._cb["launch"]()

    def _on_abort(self) -> None:
        if messagebox.askyesno("Confirmar Abort",
                               "¿Abortar la misión completa? Esta acción no se puede deshacer."):
            self._cb["abort"]()

    def _on_add_phase(self) -> None:
        name = self._f_name.get()
        dur  = self._read_duration()
        if not name:
            messagebox.showwarning("Datos incompletos", "El nombre de la fase es obligatorio.")
            return
        if dur is None:
            return
        self._clear_phase_fields()
        self._cb["add_phase"](name, dur, self._read_risk(), self._f_notes.get())

    def _on_contingency(self) -> None:
        after = self._f_after.get()
        name  = self._f_name.get()
        dur   = self._read_duration()
        if not after or not name:
            messagebox.showwarning("Datos incompletos",
                                   "Complete el nombre de la fase y el campo 'insertar después de'.")
            return
        if dur is None:
            return
        self._clear_phase_fields()
        self._f_after.clear()
        self._cb["insert_contingency"](after, name, dur, self._read_risk(), self._f_notes.get())

    def _on_remove(self) -> None:
        name = self._f_remove.get()
        if not name:
            messagebox.showwarning("Datos incompletos",
                                   "Ingrese el nombre exacto de la fase a eliminar.")
            return
        self._f_remove.clear()
        self._cb["remove_phase"](name)

    def _on_advance(self)  -> None: self._cb["advance"]()
    def _on_rollback(self) -> None: self._cb["rollback"]()
    def _on_view_fwd(self) -> None: self._cb["view_forward"]()
    def _on_view_bwd(self) -> None: self._cb["view_backward"]()
