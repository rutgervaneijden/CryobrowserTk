import tkinter as tk
from collections import Counter
from collections.abc import Callable
from tkinter import ttk

from .areas import Area


class AreaFilter(ttk.LabelFrame):
    columns = 2

    def __init__(self, master: tk.Misc, title: str, areas: frozenset[Area], on_change: Callable[[], None]):
        super().__init__(master, text=title, padding=8)
        self._on_change = on_change
        self._enabled = {}
        self._labels = {}
        rows = -(-len(areas) // self.columns)
        for column in range(self.columns):
            self.columnconfigure(column, weight=1, uniform='area')
        for index, area in enumerate(area for area in Area if area in areas):
            column, row = divmod(index, rows)
            self._enabled[area] = tk.BooleanVar(self, value=True)
            self._labels[area] = tk.StringVar(self, value=area)
            ttk.Checkbutton(
                self, textvariable=self._labels[area], variable=self._enabled[area],
                command=on_change).grid(row=row, column=column, sticky='w')

        buttons = ttk.Frame(self)
        buttons.grid(row=rows, column=0, columnspan=self.columns, sticky='w', pady=(6, 0))
        ttk.Button(buttons, text='All', width=-4, command=lambda: self._set_all(True)).pack(side='left')
        ttk.Button(buttons, text='None', width=-4, command=lambda: self._set_all(False)).pack(side='left')

    @property
    def selected(self) -> frozenset[Area]:
        return frozenset(area for area, enabled in self._enabled.items() if enabled.get())

    def show_counts(self, counts: Counter[Area]):
        for area, label in self._labels.items():
            label.set(f'{area} ({counts[area]})')

    def clear_counts(self):
        for area, label in self._labels.items():
            label.set(area)

    def _set_all(self, enabled: bool):
        for variable in self._enabled.values():
            variable.set(enabled)
        self._on_change()
