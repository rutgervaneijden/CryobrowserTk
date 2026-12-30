import tkinter as tk
from collections.abc import Callable


def bind_scroll(widget: tk.Misc, callback: Callable[[tk.Event, float], None]):
    legacy_aqua = tk.TkVersion < 8.7 and widget.tk.call('tk', 'windowingsystem') == 'aqua'
    notch = 1 if legacy_aqua else 120

    def on_wheel(event):
        callback(event, event.delta / notch)
        return 'break'

    def on_touchpad(event):
        low = event.delta & 0xffff
        pixels = low if low < 0x8000 else low - 0x10000
        if pixels:
            callback(event, pixels / 60)
        return 'break'

    widget.bind('<MouseWheel>', on_wheel)
    if tk.TkVersion >= 9:
        widget.bind('<TouchpadScroll>', on_touchpad)
    if widget.tk.call('tk', 'windowingsystem') == 'x11':
        widget.bind('<Button-4>', lambda event: callback(event, 1))
        widget.bind('<Button-5>', lambda event: callback(event, -1))
