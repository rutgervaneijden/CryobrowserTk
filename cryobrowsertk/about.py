import tkinter as tk
import webbrowser
from tkinter import font, ttk

from .version import COPYRIGHT, DESCRIPTION, NAME, VERSION, WEBSITE

NOTICE = (
    'Not for navigation. The charts are shown for information only.\n\n'
    'The charts belong to the ice services that publish them.')


class About(tk.Toplevel):
    def __init__(self, master: tk.Misc):
        super().__init__(master)
        self.title(f'About {NAME}')
        self.resizable(False, False)
        self._heading = font.nametofont('TkDefaultFont', self).copy()
        self._heading.configure(weight='bold', size=round(self._heading.actual('size') * 1.5))

        frame = ttk.Frame(self, padding=24)
        frame.pack(fill='both', expand=True)
        ttk.Label(frame, text=NAME, font=self._heading).pack()
        ttk.Label(frame, text=DESCRIPTION).pack(pady=(4, 0))
        ttk.Label(frame, text=f'Version {VERSION}').pack(pady=(12, 0))
        ttk.Label(frame, text=COPYRIGHT).pack(pady=(4, 0))
        ttk.Label(frame, text=NOTICE, wraplength=340, justify='center').pack(pady=(16, 0))
        buttons = ttk.Frame(frame)
        buttons.pack(pady=(20, 0))
        ttk.Button(buttons, text='Website', command=lambda: webbrowser.open(WEBSITE)).pack(side='left', padx=4)
        ttk.Button(buttons, text='OK', command=self.destroy).pack(side='left', padx=4)
