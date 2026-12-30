import tkinter as tk
from collections.abc import Callable, Iterable
from tkinter import ttk


class AllNoneButtons(ttk.Frame):
    def __init__(self, master: tk.Misc, variables: Iterable[tk.BooleanVar], on_change: Callable[[], None]):
        super().__init__(master)
        self._variables = tuple(variables)
        self._on_change = on_change
        ttk.Button(self, text='All', width=-4, command=lambda: self._set_all(True)).pack(side='left')
        ttk.Button(self, text='None', width=-4, command=lambda: self._set_all(False)).pack(side='left')

    def _set_all(self, enabled: bool):
        for variable in self._variables:
            variable.set(enabled)
        self._on_change()
