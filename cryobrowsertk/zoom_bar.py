import tkinter as tk
from platform import system
from tkinter import ttk

from .image_view import ImageView
from .tooltip import Tooltip

ZOOM_STEP = 1.25


class ZoomBar(ttk.Frame):
    def __init__(self, master: tk.Misc):
        super().__init__(master)
        self._view = None
        modifier = '⌘' if system() == 'Darwin' else 'Ctrl'
        self._label = ttk.Label(self, text='100%', width=6, anchor='center')
        self._button('\u2212', f'Zoom out ({modifier} -)', self.zoom_out)
        self._label.pack(side='left')
        self._button('+', f'Zoom in ({modifier} =)', self.zoom_in)
        self._button('Fit', f'Fit to window ({modifier} 0)', self.fit)
        self._button('1:1', f'Actual size ({modifier} 1)', self.actual_size)

    def attach(self, view: ImageView):
        self._view = view
        key = 'Command' if system() == 'Darwin' else 'Control'
        for sequence, command in (
            (f'<{key}-equal>', self.zoom_in),
            (f'<{key}-plus>', self.zoom_in),
            (f'<{key}-minus>', self.zoom_out),
            (f'<{key}-Key-0>', self.fit),
            (f'<{key}-Key-1>', self.actual_size),
        ):
            self.winfo_toplevel().bind(sequence, lambda _event, command=command: command())

    def show_zoom(self, percentage: float):
        self._label.configure(text=f'{percentage:.0f}%')

    def zoom_in(self):
        self._view.zoom_by(ZOOM_STEP)

    def zoom_out(self):
        self._view.zoom_by(1 / ZOOM_STEP)

    def fit(self):
        self._view.fit()

    def actual_size(self):
        self._view.actual_size()

    def _button(self, text: str, tip: str, command):
        button = ttk.Button(self, text=text, width=-3, command=command)
        button.pack(side='left')
        Tooltip(button, tip)
