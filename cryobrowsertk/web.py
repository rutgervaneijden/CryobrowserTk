from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from bs4 import BeautifulSoup
from requests import get, head

from .areas import ALL_AREAS, Area

TIMEOUT = 10, 30
WORKERS = 8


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


def available(candidates: list[Chart]) -> list[Chart]:
    with ThreadPoolExecutor(WORKERS) as pool:
        found = list(pool.map(_exists, candidates))
    return [chart for chart, exists in zip(candidates, found) if exists]


def _exists(chart: Chart) -> bool:
    return head(chart.url, timeout=TIMEOUT).status_code == 200


def charts(
        base_url: str, accept: Callable[[str], bool], areas: Callable[[str], frozenset[Area]]) -> list[Chart]:
    names = [(url, url.rsplit('/', 1)[-1]) for url in links(base_url, accept)]
    return [Chart(url, name, areas(name)) for url, name in names]
