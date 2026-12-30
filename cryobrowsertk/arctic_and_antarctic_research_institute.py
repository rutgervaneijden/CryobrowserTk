from datetime import date

from .areas import ARCTIC_AREAS, Area
from .web import Chart, charts

ARCHIVE = 'http://wdc.aari.ru/datasets/d0040'

PRODUCTS = {
    'arctic': ARCTIC_AREAS - {Area.GREAT_LAKES},
    'nsr': frozenset({Area.ARCTIC_OCEAN, Area.SVALBARD, Area.ALASKA}),
}


def arctic_and_antarctic_research_institute(days: list[date]) -> list[Chart]:
    periods = tuple(f'-{day:%Y%m%d}_' for day in days)
    years = dict.fromkeys(day.year for day in days)
    return charts(
        [f'{ARCHIVE}/{product}/png/{year}/' for product in PRODUCTS for year in years],
        lambda href: href.endswith('.png') and any(period in href for period in periods),
        lambda name: PRODUCTS['nsr' if name.startswith('blended_nsrice') else 'arctic'])
