import tkinter as tk
from datetime import date
from pathlib import Path
from platform import system
from tkinter import ttk

from .about import About
from .all_none_buttons import AllNoneButtons
from .area_filter import AreaFilter
from .areas import ANTARCTIC_AREAS, ARCTIC_AREAS
from .cache import ensure_cache_folder, open_cache_folder
from .date_picker import DatePicker
from .fetcher import LOOKBACK, ChartReady, Failed, Fetcher, Finished, Found, Progress, Results, Searching
from .image_view import ImageView
from .settings import Settings
from .sources import DISABLED_BY_DEFAULT, SOURCES
from .thumbnails import Thumbnails
from .tooltip import Tooltip
from .user_manual import UserManual
from .version import NAME
from .zoom_bar import ZoomBar

POLL_INTERVAL = 50
SOURCE_COLUMNS = 2


class Main(tk.Tk):
    def __init__(self):
        super().__init__(className='Cryobrowser')
        ensure_cache_folder()
        self.title(NAME)
        width = min(1440, self.winfo_screenwidth() - 60)
        height = min(960, self.winfo_screenheight() - 110)
        self.geometry(f'{width}x{height}')
        self.fetcher = None
        self.results = Results()
        self.windows = {}
        self._poll_timer = None
        self._status_timer = None

        self._build_menu()
        self._build_status_bar()
        self._build_sidebar()
        self._build_charts()
        self._build_browser()
        self.show_status('Pick a date to fetch charts')
        self.protocol('WM_DELETE_WINDOW', self.close)

    def _build_menu(self):
        menu_bar = tk.Menu(self)
        menu = tk.Menu(menu_bar, tearoff=False)
        if system() == 'Darwin':
            menu.add_command(label='Open cache folder…', command=open_cache_folder)
            menu_bar.add_cascade(label='File', menu=menu)
            self.createcommand('tk::mac::ShowPreferences', self.open_settings)
            self.createcommand('tk::mac::Quit', self.close)
            self.createcommand('tkAboutDialog', self.open_about)
        else:
            menu.add_command(label='Open cache folder', underline=5, command=open_cache_folder)
            menu.add_separator()
            menu.add_command(label='Options', underline=0, command=self.open_settings)
            menu_bar.add_cascade(label='Tools', underline=0, menu=menu)
        help_menu = tk.Menu(menu_bar, tearoff=False)
        help_menu.add_command(label='User manual', underline=0, command=self.open_user_manual)
        help_menu.add_separator()
        help_menu.add_command(label='About', underline=0, command=self.open_about)
        menu_bar.add_cascade(label='Help', underline=0, menu=help_menu)
        self.configure(menu=menu_bar)

    def _build_status_bar(self):
        self.status = ttk.Label(self, padding=(12, 4))
        self.status.pack(side='bottom', fill='x')

    def _build_sidebar(self):
        sidebar = ttk.Frame(self, padding=(12, 12, 6, 0))
        sidebar.pack(side='left', fill='y')

        date_group = ttk.LabelFrame(sidebar, text='Date', padding=8)
        date_group.pack(fill='x')
        self.calendar = DatePicker(date_group, date.today(), self.select_date)
        self.calendar.pack(fill='x')
        self.latest = tk.BooleanVar(self, value=False)
        latest = ttk.Checkbutton(
            date_group, text='Show latest charts up to this date', variable=self.latest, command=self.toggle_latest)
        latest.pack(anchor='w', pady=(8, 0))
        Tooltip(latest, f'Shows the most recent version of each chart, up to {LOOKBACK} days old')

        sources = ttk.LabelFrame(sidebar, text='Sources', padding=8)
        sources.pack(fill='x', pady=8)
        self.sources = {}
        rows = -(-len(SOURCES) // SOURCE_COLUMNS)
        for index, name in enumerate(SOURCES):
            column, row = divmod(index, rows)
            sources.columnconfigure(column, weight=1)
            self.sources[name] = tk.BooleanVar(self, value=name not in DISABLED_BY_DEFAULT)
            ttk.Checkbutton(
                sources, text=name, variable=self.sources[name],
                command=self.refresh).grid(row=row, column=column, sticky='w')
        AllNoneButtons(sources, self.sources.values(), self.refresh).grid(
            row=rows, column=0, columnspan=SOURCE_COLUMNS, sticky='w', pady=(6, 0))

        self.zones = (
            AreaFilter(sidebar, 'Arctic zones', ARCTIC_AREAS, self.filter_areas),
            AreaFilter(sidebar, 'Antarctic zones', ANTARCTIC_AREAS, self.filter_areas))
        for zones in self.zones:
            zones.pack(fill='x', pady=(0, 8))

    def _build_charts(self):
        container = ttk.Frame(self, padding=(6, 12, 6, 0))
        container.pack(side='left', fill='y')
        self.charts_group = ttk.LabelFrame(container, padding=8)
        self.charts_group.pack(fill='both', expand=True)
        self.thumbnails = Thumbnails(self.charts_group, self.select_chart)
        self.thumbnails.pack(fill='both', expand=True)
        self._update_charts_title()

    def _update_charts_title(self):
        day = self.calendar.selected
        period = 'up to' if self.latest.get() else 'for'
        self.charts_group.configure(text=f'Available charts {period} {day.day} {day:%b %Y}')

    def _build_browser(self):
        container = ttk.Frame(self, padding=(6, 12, 12, 0))
        container.pack(side='left', fill='both', expand=True)
        browser = ttk.LabelFrame(container, text='Chart browser', padding=8)
        browser.pack(fill='both', expand=True)
        zoom_bar = ZoomBar(browser)
        zoom_bar.pack(side='top', fill='x', pady=(0, 8))
        self.info = ttk.Label(browser)
        self.info.pack(side='bottom', fill='x', pady=(4, 0))
        self.image_view = ImageView(browser, zoom_bar.show_zoom)
        self.image_view.pack(fill='both', expand=True)
        zoom_bar.attach(self.image_view)

    def open_settings(self):
        self._open(Settings)

    def open_user_manual(self):
        self._open(UserManual)

    def open_about(self):
        self._open(About)

    def _open(self, kind: type[tk.Toplevel]):
        window = self.windows.get(kind)
        if window and window.winfo_exists():
            window.lift()
            window.focus_set()
        else:
            self.windows[kind] = kind(self)

    def select_date(self):
        self.results = Results()
        for zones in self.zones:
            zones.clear_counts()
        self.refresh()

    def toggle_latest(self):
        self._update_charts_title()
        if self.fetcher:
            self.refresh()

    def filter_areas(self):
        if self.fetcher:
            self.refresh()

    def refresh(self):
        self.interrupt()
        self.thumbnails.clear()
        self._update_charts_title()
        sources = [name for name, enabled in self.sources.items() if enabled.get()]
        areas = frozenset().union(*(zones.selected for zones in self.zones))
        self.fetcher = Fetcher(self.calendar.selected, self.latest.get(), sources, areas, self.results)
        self.fetcher.start()
        self._poll()

    def _poll(self):
        self._poll_timer = self.after(POLL_INTERVAL, self._poll)
        for event in self.fetcher.events():
            match event:
                case Searching(source):
                    self.show_status(f'Searching {source}')
                case Found(counts):
                    for zones in self.zones:
                        zones.show_counts(counts)
                case Progress(done, total, name):
                    self.show_status(f'Fetching {name} ({done} of {total})')
                case ChartReady(path, thumbnail):
                    self.thumbnails.add(path, thumbnail)
                case Failed(message):
                    self.show_status(message)
                    self._stop_polling()
                case Finished():
                    self.show_status('Fetcher finished', 3000)
                    self._stop_polling()

    def _stop_polling(self):
        if self._poll_timer:
            self.after_cancel(self._poll_timer)
            self._poll_timer = None

    def select_chart(self, path: Path):
        try:
            width, height = self.image_view.set_image(path)
            size = path.stat().st_size / 1024
        except OSError as error:
            self.show_status(f'Could not open {path.name}: {error}')
            return
        self.info.configure(text=f'{path}   |   {width}x{height}   |   {size:.1f} KB')

    def show_status(self, message: str, timeout: int | None = None):
        if self._status_timer:
            self.after_cancel(self._status_timer)
            self._status_timer = None
        self.status.configure(text=message)
        if timeout:
            self._status_timer = self.after(timeout, self.show_status, '')

    def interrupt(self):
        self._stop_polling()
        if self.fetcher:
            self.fetcher.interrupt()

    def close(self):
        self.interrupt()
        self.destroy()
