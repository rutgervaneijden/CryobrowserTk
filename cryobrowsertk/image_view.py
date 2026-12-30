import tkinter as tk
from collections.abc import Callable
from math import ceil, floor
from pathlib import Path

from PIL import Image, ImageTk

from .scrolling import bind_scroll


class ImageView(tk.Canvas):
    min_scale, max_scale = 0.1, 2

    def __init__(self, master: tk.Misc, on_zoom: Callable[[float], None]):
        super().__init__(master, highlightthickness=0, borderwidth=0, cursor='fleur')
        self._on_zoom = on_zoom
        self._image = None
        self._photo = None
        self._item = self.create_image(0, 0, anchor='nw')
        self._scale = 1.0
        self._left = 0.0
        self._top = 0.0
        self._fit = True
        self._drag = None
        self._pending = None

        self.bind('<Configure>', self._on_resize)
        self.bind('<ButtonPress-1>', self._on_press)
        self.bind('<B1-Motion>', self._on_drag)
        self.bind('<Double-Button-1>', self._on_double_click)
        bind_scroll(self, self._on_scroll)

    def set_image(self, path: Path) -> tuple[int, int]:
        with Image.open(path) as image:
            self._image = image.convert('RGBA')
        self.fit()
        return self._image.size

    def fit(self):
        self._fit = True
        if self._image:
            width, height = self._image.size
            self._scale = min(self.winfo_width() / width, self.winfo_height() / height, 1.0)
        self._scale_changed()

    def actual_size(self):
        self._fit = False
        self._zoom_to(1.0, self.winfo_width() / 2, self.winfo_height() / 2)

    def zoom_by(self, factor: float, x: float | None = None, y: float | None = None):
        scale = min(max(self._scale * factor, self.min_scale), self.max_scale)
        if not self._image or scale == self._scale:
            return
        self._fit = False
        self._zoom_to(
            scale,
            self.winfo_width() / 2 if x is None else x,
            self.winfo_height() / 2 if y is None else y)

    def _zoom_to(self, scale: float, x: float, y: float):
        ratio = scale / self._scale
        self._left = x - (x - self._left) * ratio
        self._top = y - (y - self._top) * ratio
        self._scale = scale
        self._scale_changed()

    def _scale_changed(self):
        self._on_zoom(self._scale * 100)
        self._schedule_render()

    def _on_resize(self, _event):
        if self._fit:
            self.fit()
        else:
            self._schedule_render()

    def _on_press(self, event):
        self._drag = event.x, event.y

    def _on_drag(self, event):
        if not self._drag:
            return
        self._left += event.x - self._drag[0]
        self._top += event.y - self._drag[1]
        self._drag = event.x, event.y
        self._clamp()
        self._schedule_render()

    def _on_double_click(self, _event):
        if self._fit:
            self.actual_size()
        else:
            self.fit()

    def _on_scroll(self, event, notches: float):
        self.zoom_by(1.25 ** notches, event.x, event.y)

    def _clamp(self):
        self._left = self._clamp_axis(self._left, self._image.width * self._scale, self.winfo_width())
        self._top = self._clamp_axis(self._top, self._image.height * self._scale, self.winfo_height())

    @staticmethod
    def _clamp_axis(offset: float, size: float, available: int) -> float:
        if size <= available:
            return (available - size) / 2
        return min(max(offset, available - size), 0)

    def _schedule_render(self):
        if self._image and not self._pending:
            self._pending = self.after_idle(self._render)

    def _render(self):
        self._pending = None
        self._clamp()
        width, height = self._image.size
        x0 = max(floor(-self._left / self._scale), 0)
        y0 = max(floor(-self._top / self._scale), 0)
        x1 = min(ceil((self.winfo_width() - self._left) / self._scale), width)
        y1 = min(ceil((self.winfo_height() - self._top) / self._scale), height)
        size = max(round((x1 - x0) * self._scale), 1), max(round((y1 - y0) * self._scale), 1)
        resample = Image.Resampling.NEAREST if self._scale >= 2 else Image.Resampling.BILINEAR
        visible = self._image.resize(size, resample, box=(x0, y0, x1, y1), reducing_gap=2.0)
        self._photo = ImageTk.PhotoImage(visible, master=self)
        self.itemconfigure(self._item, image=self._photo)
        self.coords(self._item, self._left + x0 * self._scale, self._top + y0 * self._scale)
