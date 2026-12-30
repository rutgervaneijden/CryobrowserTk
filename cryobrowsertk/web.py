from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from bs4 import BeautifulSoup
from requests import ConnectionError, RequestException, get, head

from .areas import ALL_AREAS, Area

TIMEOUT = 10, 30
WORKERS = 8
ATTEMPTS = 2


@dataclass
class Chart:
    url: str
    name: str
    areas: frozenset[Area] = ALL_AREAS


def links(base_url: str, accept: Callable[[str], bool]) -> list[str]:
    response = get(base_url, timeout=TIMEOUT)
    soup = BeautifulSoup(response.content, 'html.parser')
    hrefs = dict.fromkeys(a['href'] for a in soup.find_all('a', href=True))
    return [f'{base_url}{href}' for href in hrefs if accept(href)]


def available(candidates: list[Chart], workers: int = WORKERS) -> list[Chart]:
    with ThreadPoolExecutor(workers) as pool:
        found = list(pool.map(_exists, candidates))
    if all(exists is None for exists in found):
        raise ConnectionError('No response')
    return [chart for chart, exists in zip(candidates, found) if exists is not False]


def _exists(chart: Chart) -> bool | None:
    for _ in range(ATTEMPTS):
        try:
            return head(chart.url, timeout=TIMEOUT).status_code == 200
        except RequestException:
            continue
    return None


def charts(
        base_url: str, accept: Callable[[str], bool], areas: Callable[[str], frozenset[Area]]) -> list[Chart]:
    names = [(url, url.rsplit('/', 1)[-1]) for url in links(base_url, accept)]
    return [Chart(url, name, areas(name)) for url, name in names]
