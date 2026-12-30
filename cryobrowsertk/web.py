import re
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from bs4 import BeautifulSoup
from requests import ConnectionError, RequestException, Session, get
from requests.adapters import HTTPAdapter

from .areas import ALL_AREAS, Area

TIMEOUT = 10, 30
WORKERS = 8
ATTEMPTS = 2
STAMP = re.compile(r'(?:\d{8}-)?(\d{8,12})')


@dataclass
class Chart:
    url: str
    name: str
    areas: frozenset[Area] = ALL_AREAS

    @property
    def series(self) -> str:
        return STAMP.sub('', self.name, count=1)

    @property
    def stamp(self) -> str:
        match = STAMP.search(self.name)
        return match[1] if match else ''


def newest(charts: list[Chart]) -> list[Chart]:
    latest = {}
    for chart in charts:
        if chart.series not in latest or chart.stamp > latest[chart.series].stamp:
            latest[chart.series] = chart
    return list(latest.values())


def available(days: list[list[Chart]], workers: int = WORKERS) -> list[Chart]:
    found = []
    with Session() as session, ThreadPoolExecutor(workers) as pool:
        session.mount('https://', HTTPAdapter(pool_maxsize=workers))
        for candidates in days:
            known = {chart.series for chart in found}
            candidates = [chart for chart in candidates if chart.series not in known]
            if not candidates:
                break
            answers = list(pool.map(lambda chart: _exists(session, chart), candidates))
            if all(answer is None for answer in answers):
                if found:
                    break
                raise ConnectionError('No response')
            found += [chart for chart, answer in zip(candidates, answers) if answer is not False]
    return found


def _exists(session: Session, chart: Chart) -> bool | None:
    for _ in range(ATTEMPTS):
        try:
            return session.head(chart.url, timeout=TIMEOUT).status_code == 200
        except RequestException:
            continue
    return None


def links(base_urls: list[str], accept: Callable[[str], bool]) -> list[str]:
    with ThreadPoolExecutor(WORKERS) as pool:
        pages = list(pool.map(_hrefs, base_urls))
    return [f'{base_url}{href}' for base_url, hrefs in zip(base_urls, pages) for href in hrefs if accept(href)]


def _hrefs(url: str) -> list[str]:
    soup = BeautifulSoup(get(url, timeout=TIMEOUT).content, 'html.parser')
    return list(dict.fromkeys(a['href'] for a in soup.find_all('a', href=True)))


def charts(
        base_urls: list[str], accept: Callable[[str], bool],
        areas: Callable[[str], frozenset[Area]]) -> list[Chart]:
    names = [(url, url.rsplit('/', 1)[-1]) for url in links(base_urls, accept)]
    return [Chart(url, name, areas(name)) for url, name in names]
