import tkinter as tk
from platform import system
from tkinter import ttk

from .cache import clear_cache


class Settings(tk.Toplevel):
    def __init__(self, master: tk.Misc):
        super().__init__(master)
        self.title('Settings' if system() == 'Darwin' else 'Options')
        self.geometry('640x480')
        frame = ttk.Frame(self, padding=12)
        frame.pack(fill='both', expand=True)
        ttk.Button(frame, text='Clear Cache', command=clear_cache).pack(fill='x', expand=True)
