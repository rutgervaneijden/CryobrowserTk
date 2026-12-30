from datetime import date, timedelta
from urllib.parse import unquote

from .areas import Area
from .web import Chart, links

ARCHIVE = 'https://download.dmi.dk/public/ICESERVICE/ICECHARTS'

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


def danish_meteorological_institute(days: list[date]) -> list[Chart]:
    stamps = tuple(f'{day:%Y%m%d}' for day in days)
    years = sorted({year for day in days for year in (day.year, (day + timedelta(days=1)).year)})
    folders = [f'{ARCHIVE}/{year}/{region}/' for region in REGIONS for year in years]
    found = {}
    for url in links(folders, lambda href: _file_name(href).startswith(stamps)):
        region = url.split('/')[-2]
        name = f'DMI_{_file_name(url)[:12]}_{region}.png'
        found[name] = Chart(url, name, frozenset(REGIONS[region]))
    return list(found.values())


def _file_name(url: str) -> str:
    return unquote(url.rsplit('/', 1)[-1]).strip()
