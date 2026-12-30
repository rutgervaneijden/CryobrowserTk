import tkinter as tk
from collections.abc import Callable
from pathlib import Path
from tkinter import ttk

from PIL import Image, ImageTk

from .fetcher import THUMBNAIL_SIZE
from .scrolling import bind_scroll


class Thumbnails(ttk.Frame):
    padding = 8
    label_height = 36
    cell_width = THUMBNAIL_SIZE + 2 * padding
    cell_height = THUMBNAIL_SIZE + label_height + 2 * padding

    def __init__(self, master: tk.Misc, on_select: Callable[[Path], None]):
        super().__init__(master)
        self._on_select = on_select
        self._paths = []
        self._photos = []
        self._selected = None
        self._selected_path = None
        self._columns = 1

        palette = tk.Listbox(self)
        self._foreground = palette['foreground']
        self._select_background = palette['selectbackground']
        self._select_foreground = palette['selectforeground']
        self.canvas = tk.Canvas(
            self, width=self.cell_width, height=0, background=palette['background'],
            highlightthickness=0, borderwidth=0, yscrollincrement=1)
        palette.destroy()

        scrollbar = ttk.Scrollbar(self, orient='vertical', command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side='right', fill='y')
        self.canvas.pack(side='left', fill='both', expand=True)
        self.canvas.bind('<Configure>', self._on_resize)
        self.canvas.bind('<Button-1>', self._on_click)
        bind_scroll(self.canvas, self._on_scroll)

    def clear(self):
        self.canvas.delete('all')
        self._paths.clear()
        self._photos.clear()
        self._selected = None
        self._update_scroll_region()
        self.canvas.yview_moveto(0)

    def add(self, path: Path, thumbnail: Image.Image):
        index = len(self._paths)
        photo = ImageTk.PhotoImage(thumbnail, master=self.canvas)
        self._paths.append(path)
        self._photos.append(photo)
        x, y = self._position(index)
        middle = x + self.cell_width / 2
        tag = f'cell{index}'
        self.canvas.create_rectangle(
            x + 2, y + 2, x + self.cell_width - 2, y + self.cell_height - 2,
            width=0, tags=(tag, f'background{index}'))
        self.canvas.create_image(
            middle, y + self.padding + THUMBNAIL_SIZE / 2, image=photo, tags=tag)
        self.canvas.create_text(
            middle, y + self.padding + THUMBNAIL_SIZE + 4, text=path.name, anchor='n',
            width=THUMBNAIL_SIZE, justify='center', fill=self._foreground, font='TkSmallCaptionFont',
            tags=(tag, f'label{index}'))
        self._update_scroll_region()
        if path == self._selected_path:
            self._highlight(index)

    def _position(self, index: int, columns: int | None = None) -> tuple[int, int]:
        row, column = divmod(index, columns or self._columns)
        return column * self.cell_width, row * self.cell_height

    def _update_scroll_region(self):
        rows = -(-len(self._paths) // self._columns)
        height = max(rows * self.cell_height, self.canvas.winfo_height())
        margin = max(self.canvas.winfo_width() - self._columns * self.cell_width, 0) // 2
        self.canvas.configure(scrollregion=(-margin, 0, self.canvas.winfo_width() - margin, height))
        self.canvas.xview_moveto(0)

    def _on_resize(self, event):
        columns = max(event.width // self.cell_width, 1)
        if columns != self._columns:
            for index in range(len(self._paths)):
                old_x, old_y = self._position(index)
                new_x, new_y = self._position(index, columns)
                self.canvas.move(f'cell{index}', new_x - old_x, new_y - old_y)
            self._columns = columns
        self._update_scroll_region()

    def _on_scroll(self, _event, notches: float):
        self.canvas.yview_scroll(-round(notches * 60), 'units')

    def _on_click(self, event):
        column = int(self.canvas.canvasx(event.x) // self.cell_width)
        row = int(self.canvas.canvasy(event.y) // self.cell_height)
        index = row * self._columns + column
        if 0 <= column < self._columns and index < len(self._paths):
            self._highlight(index)
            self._on_select(self._paths[index])

    def _highlight(self, index: int):
        if self._selected is not None:
            self.canvas.itemconfigure(f'background{self._selected}', fill='')
            self.canvas.itemconfigure(f'label{self._selected}', fill=self._foreground)
        self.canvas.itemconfigure(f'background{index}', fill=self._select_background)
        self.canvas.itemconfigure(f'label{index}', fill=self._select_foreground)
        self._selected = index
        self._selected_path = self._paths[index]
