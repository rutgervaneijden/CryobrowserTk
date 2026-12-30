import tkinter as tk
from tkinter import ttk


class Tooltip:
    delay = 600

    def __init__(self, widget: tk.Misc, text: str):
        self.widget = widget
        self.text = text
        self._timer = None
        self._window = None
        widget.bind('<Enter>', self._schedule, add='+')
        widget.bind('<Leave>', self._hide, add='+')
        widget.bind('<ButtonPress>', self._hide, add='+')
        widget.bind('<Destroy>', self._hide, add='+')

    def _schedule(self, _event):
        self._hide()
        self._timer = self.widget.after(self.delay, self._show)

    def _show(self):
        self._timer = None
        self._window = tk.Toplevel(self.widget)
        self._window.wm_overrideredirect(True)
        x = self.widget.winfo_rootx()
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self._window.wm_geometry(f'+{x}+{y}')
        ttk.Label(self._window, text=self.text, padding=(6, 3)).pack()

    def _hide(self, _event=None):
        if self._timer:
            self.widget.after_cancel(self._timer)
            self._timer = None
        if self._window:
            self._window.destroy()
            self._window = None
