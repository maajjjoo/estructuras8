"""
ui/widgets.py
Reusable Tkinter components. No business logic — pure presentation.
"""

import tkinter as tk
from ui import theme as th


class Field(tk.Frame):
    """Labeled text entry with animated focus border."""

    def __init__(self, parent: tk.Widget, label: str, **kw):
        super().__init__(parent, bg=th.BG_SIDEBAR, **kw)

        tk.Label(self, text=label.upper(), bg=th.BG_SIDEBAR,
                 fg=th.TEXT_DIM, font=th.FONT_TINY).pack(anchor="w", pady=(6, 2))

        self._border = tk.Frame(self, bg=th.BORDER_SUBTLE, padx=1, pady=1)
        self._border.pack(fill="x")

        inner = tk.Frame(self._border, bg=th.BG_INPUT)
        inner.pack(fill="x")

        self._var = tk.StringVar()
        entry = tk.Entry(inner, textvariable=self._var,
                         bg=th.BG_INPUT, fg=th.TEXT, font=th.FONT_BODY,
                         relief="flat", insertbackground=th.ACCENT,
                         highlightthickness=0, bd=0)
        entry.pack(fill="x", ipady=7, padx=10)

        entry.bind("<FocusIn>",  lambda _: self._border.config(bg=th.ACCENT))
        entry.bind("<FocusOut>", lambda _: self._border.config(bg=th.BORDER_SUBTLE))

    def get(self) -> str:
        return self._var.get().strip()

    def clear(self) -> None:
        self._var.set("")


class DropField(tk.Frame):
    """Labeled OptionMenu with consistent dark styling."""

    def __init__(self, parent: tk.Widget, label: str, options: list[str], **kw):
        super().__init__(parent, bg=th.BG_SIDEBAR, **kw)

        tk.Label(self, text=label.upper(), bg=th.BG_SIDEBAR,
                 fg=th.TEXT_DIM, font=th.FONT_TINY).pack(anchor="w", pady=(6, 2))

        self._var = tk.StringVar(value=options[0])
        border = tk.Frame(self, bg=th.BORDER_SUBTLE, padx=1, pady=1)
        border.pack(fill="x")

        menu = tk.OptionMenu(border, self._var, *options)
        menu.config(bg=th.BG_INPUT, fg=th.TEXT, font=th.FONT_BODY,
                    relief="flat", highlightthickness=0, bd=0,
                    activebackground=th.BG_PANEL, activeforeground=th.ACCENT)
        menu["menu"].config(bg=th.BG_PANEL, fg=th.TEXT, font=th.FONT_BODY,
                            activebackground=th.ACCENT, activeforeground=th.BG_ROOT,
                            bd=0, relief="flat")
        menu.pack(fill="x", ipady=5, padx=2)

    def get(self) -> str:
        return self._var.get()


class ActionButton(tk.Button):
    """Flat button with hover effect."""

    def __init__(self, parent: tk.Widget, text: str, command,
                 color: str = th.ACCENT, fg: str = th.BG_ROOT,
                 hover: str | None = None, **kw):
        self._color = color
        self._hover = hover or th.ACCENT_SOFT
        super().__init__(parent, text=text, command=command,
                         bg=color, fg=fg, font=th.FONT_BODY,
                         relief="flat", cursor="hand2",
                         padx=12, pady=8, bd=0,
                         activebackground=self._hover,
                         activeforeground=fg, **kw)
        self.bind("<Enter>", lambda _: self.config(bg=self._hover))
        self.bind("<Leave>", lambda _: self.config(bg=self._color))


class SectionHeader(tk.Frame):
    """Section title with a cyan left-border accent."""

    def __init__(self, parent: tk.Widget, text: str, **kw):
        super().__init__(parent, bg=th.BG_SIDEBAR, pady=2, **kw)
        tk.Frame(self, bg=th.ACCENT, width=3).pack(side="left", fill="y", padx=(0, 10))
        tk.Label(self, text=text, bg=th.BG_SIDEBAR,
                 fg=th.TEXT_MUTED, font=th.FONT_BADGE).pack(side="left", anchor="w")


class Divider(tk.Frame):
    """1-pixel horizontal rule."""

    def __init__(self, parent: tk.Widget, **kw):
        super().__init__(parent, bg=th.BORDER_SUBTLE, height=1, **kw)


class StatBadge(tk.Frame):
    """Small stat display: value on top, label below."""

    def __init__(self, parent: tk.Widget, label: str, value: str = "—", **kw):
        super().__init__(parent, bg=th.BG_BADGE, padx=12, pady=6, **kw)
        self._val_lbl = tk.Label(self, text=value, bg=th.BG_BADGE,
                                 fg=th.ACCENT, font=th.FONT_STAT_VAL)
        self._val_lbl.pack()
        tk.Label(self, text=label, bg=th.BG_BADGE,
                 fg=th.TEXT_DIM, font=th.FONT_STAT_LBL).pack()

    def set(self, value: str) -> None:
        self._val_lbl.config(text=value)
