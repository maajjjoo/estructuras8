"""
widgets.py
Reusable Tkinter widget components for the Mission Control Center UI.
"""

import tkinter as tk
import theme as th


class Field(tk.Frame):
    """Labeled text entry with focus highlight."""

    def __init__(self, parent: tk.Widget, label: str, **kw):
        super().__init__(parent, bg=th.BG_SIDEBAR, **kw)

        tk.Label(
            self, text=label.upper(),
            bg=th.BG_SIDEBAR, fg=th.TEXT_DIM, font=th.FONT_TINY,
        ).pack(anchor="w", pady=(4, 1))

        container = tk.Frame(self, bg=th.BORDER_SUBTLE, padx=1, pady=1)
        container.pack(fill="x")

        self._var = tk.StringVar()
        self._entry = tk.Entry(
            container, textvariable=self._var,
            bg=th.BG_INPUT, fg=th.TEXT, font=th.FONT_BODY,
            relief="flat", insertbackground=th.ACCENT,
            highlightthickness=0, bd=0,
        )
        self._entry.pack(fill="x", ipady=6, padx=6)

        self._entry.bind("<FocusIn>",  lambda _: container.config(bg=th.ACCENT))
        self._entry.bind("<FocusOut>", lambda _: container.config(bg=th.BORDER_SUBTLE))

    def get(self) -> str:
        return self._var.get().strip()

    def clear(self) -> None:
        self._var.set("")


class DropField(tk.Frame):
    """Labeled dropdown with consistent styling."""

    def __init__(self, parent: tk.Widget, label: str, options: list[str], **kw):
        super().__init__(parent, bg=th.BG_SIDEBAR, **kw)

        tk.Label(
            self, text=label.upper(),
            bg=th.BG_SIDEBAR, fg=th.TEXT_DIM, font=th.FONT_TINY,
        ).pack(anchor="w", pady=(4, 1))

        self._var = tk.StringVar(value=options[0])
        container = tk.Frame(self, bg=th.BORDER_SUBTLE, padx=1, pady=1)
        container.pack(fill="x")

        menu = tk.OptionMenu(container, self._var, *options)
        menu.config(
            bg=th.BG_INPUT, fg=th.TEXT, font=th.FONT_BODY,
            relief="flat", highlightthickness=0, bd=0,
            activebackground=th.BG_PANEL, activeforeground=th.ACCENT,
            indicatoron=True,
        )
        menu["menu"].config(
            bg=th.BG_PANEL, fg=th.TEXT, font=th.FONT_BODY,
            activebackground=th.ACCENT, activeforeground=th.BG_ROOT,
            bd=0, relief="flat",
        )
        menu.pack(fill="x", ipady=3)

    def get(self) -> str:
        return self._var.get()


class ActionButton(tk.Button):
    """Flat button with smooth hover color transition."""

    def __init__(
        self,
        parent: tk.Widget,
        text: str,
        command,
        color: str = th.ACCENT,
        fg: str = th.BG_ROOT,
        hover_color: str | None = None,
        **kw,
    ):
        self._color       = color
        self._hover_color = hover_color or th.ACCENT_SOFT

        super().__init__(
            parent, text=text, command=command,
            bg=color, fg=fg, font=th.FONT_BODY,
            relief="flat", cursor="hand2",
            padx=12, pady=7, bd=0,
            activebackground=self._hover_color,
            activeforeground=fg,
            **kw,
        )
        self.bind("<Enter>", lambda _: self.config(bg=self._hover_color))
        self.bind("<Leave>", lambda _: self.config(bg=self._color))


class SectionHeader(tk.Frame):
    """Styled section header with accent left-border and label."""

    def __init__(self, parent: tk.Widget, text: str, **kw):
        super().__init__(parent, bg=th.BG_SIDEBAR, **kw)

        tk.Frame(self, bg=th.ACCENT, width=3).pack(side="left", fill="y", padx=(0, 8))
        tk.Label(
            self, text=text,
            bg=th.BG_SIDEBAR, fg=th.TEXT_MUTED, font=th.FONT_BADGE,
        ).pack(side="left", anchor="w")


class Divider(tk.Frame):
    """Thin horizontal rule."""

    def __init__(self, parent: tk.Widget, **kw):
        super().__init__(parent, bg=th.BORDER_SUBTLE, height=1, **kw)
