from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from urllib.parse import unquote

from .areas import Area
from .web import Chart, links

ARCHIVE = 'https://download.dmi.dk/public/ICESERVICE/ICECHARTS'
WORKERS = 5

REGIONS = {
    'Greenland': {Area.WEST_GREENLAND, Area.EAST_GREENLAND},
    'CapeFarewell': {Area.WEST_GREENLAND, Area.EAST_GREENLAND},
    'SouthWest': {Area.WEST_GREENLAND},
    'CentralWest': {Area.WEST_GREENLAND},
    'NorthWest': {Area.WEST_GREENLAND},
    'Qaanaaq': {Area.WEST_GREENLAND},
    'North': {Area.ARCTIC_OCEAN, Area.WEST_GREENLAND, Area.EAST_GREENLAND},
    'NorthEast': {Area.EAST_GREENLAND},
    'CentralEast': {Area.EAST_GREENLAND},
    'SouthEast': {Area.EAST_GREENLAND},
}


def danish_meteorological_institute(day: date) -> list[Chart]:
    stamp = f'{day:%Y%m%d}'
    years = sorted({day.year, (day + timedelta(days=1)).year})

    def region_charts(region: str) -> list[Chart]:
        found = {}
        for year in years:
            for url in links(f'{ARCHIVE}/{year}/{region}/', lambda href: _file_name(href).startswith(stamp)):
                time = _file_name(url)[:12]
                name = f'DMI_{time}_{region}.png'
                found[name] = Chart(url, name, frozenset(REGIONS[region]))
        return [found[name] for name in sorted(found)]

    with ThreadPoolExecutor(WORKERS) as pool:
        return [chart for found in pool.map(region_charts, REGIONS) for chart in found]


def _file_name(url: str) -> str:
    return unquote(url.rsplit('/', 1)[-1]).strip()
