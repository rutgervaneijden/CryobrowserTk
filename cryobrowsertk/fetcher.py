from collections import Counter
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from queue import Empty, SimpleQueue
from threading import Event, Thread

from PIL import Image
from pypdfium2 import PdfiumError
from requests import RequestException, get

from .areas import Area
from .cache import cache_folder, ensure_cache_folder
from .pdf import pdf_to_png
from .sources import SOURCES
from .web import TIMEOUT, Chart, newest

THUMBNAIL_SIZE = 192
LOOKBACK = 14


@dataclass
class Results:
    charts: dict[tuple[str, bool], list[Chart]] = field(default_factory=dict)
    thumbnails: dict[str, Image.Image] = field(default_factory=dict)


@dataclass
class ChartReady:
    path: Path
    thumbnail: Image.Image


@dataclass
class Searching:
    source: str


@dataclass
class Found:
    counts: Counter[Area]


@dataclass
class Progress:
    done: int
    total: int
    name: str


@dataclass
class Failed:
    message: str


@dataclass
class Finished:
    pass


class Fetcher(Thread):
    def __init__(
            self, day: date, latest: bool, sources: list[str], areas: frozenset[Area], results: Results):
        super().__init__(daemon=True)
        self.day = day
        self.latest = latest
        self.sources = sources
        self.areas = areas
        self.results = results
        self._events = SimpleQueue()
        self._interrupted = Event()

    def interrupt(self):
        self._interrupted.set()

    def events(self):
        while True:
            try:
                yield self._events.get_nowait()
            except Empty:
                return

    def run(self):
        ensure_cache_folder()
        failures = {}
        charts = []
        for source in self.sources:
            if self._interrupted.is_set():
                return
            if (source, self.latest) not in self.results.charts:
                self._events.put(Searching(source))
                try:
                    self.results.charts[source, self.latest] = self._search(source)
                except RequestException:
                    failures[source] = None
                    continue
            charts += self.results.charts[source, self.latest]
            self._events.put(Found(Counter(area for chart in charts for area in chart.areas)))
        charts = [chart for chart in charts if chart.areas & self.areas]

        for i, chart in enumerate(charts, 1):
            if self._interrupted.is_set():
                return
            self._events.put(Progress(i, len(charts), chart.name))
            try:
                self._fetch(chart)
            except (RequestException, PdfiumError, OSError):
                failures[chart.name] = None

        if failures:
            self._events.put(Failed(f'Could not fetch: {", ".join(failures)}'))
        else:
            self._events.put(Finished())

    def _search(self, source: str) -> list[Chart]:
        if not self.latest:
            return SOURCES[source]([self.day])
        return newest(SOURCES[source]([self.day - timedelta(days=age) for age in range(LOOKBACK + 1)]))

    def _fetch(self, chart: Chart):
        path = cache_folder / chart.name
        if not path.exists():
            self._download(chart.url, path)
        if chart.name not in self.results.thumbnails:
            self.results.thumbnails[chart.name] = self._thumbnail(path)
        self._events.put(ChartReady(path, self.results.thumbnails[chart.name]))

    def _download(self, url: str, path: Path):
        response = get(url, timeout=TIMEOUT)
        response.raise_for_status()
        content = pdf_to_png(response.content) if url.endswith('.pdf') else response.content
        partial = path.with_name(f'{path.name}.{self.ident}.part')
        partial.write_bytes(content)
        partial.replace(path)

    def _thumbnail(self, path: Path) -> Image.Image:
        with Image.open(path) as image:
            thumbnail = image.convert('RGBA')
        thumbnail.thumbnail((THUMBNAIL_SIZE, THUMBNAIL_SIZE), Image.Resampling.LANCZOS)
        return thumbnail
