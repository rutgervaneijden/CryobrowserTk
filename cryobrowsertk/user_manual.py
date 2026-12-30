import re
import tkinter as tk
from tkinter import font, ttk

from .user_manual_text import CHAPTERS
from .version import NAME

BOLD = re.compile(r'\*\*(.+?)\*\*')
LIST_ITEM = re.compile(r'(-|\d+\.) (.*)')


class UserManual(tk.Toplevel):
    def __init__(self, master: tk.Misc):
        super().__init__(master)
        self.title(f'{NAME} user manual')
        self.geometry('860x620')
        self.minsize(560, 320)

        frame = ttk.Frame(self, padding=12)
        frame.pack(fill='both', expand=True)
        self.chapters = tk.Listbox(
            frame, width=max(len(title) for title, _ in CHAPTERS) + 2,
            exportselection=False, activestyle='none', highlightthickness=0)
        self.chapters.pack(side='left', fill='y', padx=(0, 12))
        scrollbar = ttk.Scrollbar(frame, orient='vertical')
        scrollbar.pack(side='right', fill='y')
        self.text = tk.Text(
            frame, wrap='word', font='TkDefaultFont', padx=16, pady=12, spacing2=3, spacing3=8,
            highlightthickness=0, borderwidth=0, cursor='arrow', yscrollcommand=scrollbar.set)
        self.text.pack(side='left', fill='both', expand=True)
        scrollbar.configure(command=self.text.yview)

        self._add_styles()
        self.chapters.insert('end', *(title for title, _ in CHAPTERS))
        self.chapters.bind('<<ListboxSelect>>', self._show_chapter)
        self.chapters.selection_set(0)
        self._show_chapter()

    def _add_styles(self):
        self._bold = font.nametofont('TkDefaultFont', self).copy()
        self._bold.configure(weight='bold')
        self._heading = self._bold.copy()
        self._heading.configure(size=round(self._bold.actual('size') * 1.5))
        self.text.tag_configure('heading', font=self._heading)
        self.text.tag_configure('bold', font=self._bold)
        self.text.tag_configure('item', lmargin1=8, lmargin2=28, tabs=(28,))

    def _add_line(self, line: str):
        item = LIST_ITEM.fullmatch(line)
        styles = ('item',) if item else ()
        if item:
            marker, line = item.groups()
            self.text.insert('end', f'{"•" if marker == "-" else marker}\t', styles)
        for index, part in enumerate(BOLD.split(line)):
            self.text.insert('end', part, (*styles, 'bold') if index % 2 else styles)
        self.text.insert('end', '\n', styles)

    def _show_chapter(self, _event=None):
        selection = self.chapters.curselection()
        if not selection:
            return
        title, body = CHAPTERS[selection[0]]
        self.text.configure(state='normal')
        self.text.delete('1.0', 'end')
        self.text.insert('end', f'{title}\n', 'heading')
        for line in filter(None, body.splitlines()):
            self._add_line(line)
        self.text.configure(state='disabled')
        self.text.yview_moveto(0)
