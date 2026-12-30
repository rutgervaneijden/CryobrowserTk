from datetime import date

from .areas import ANTARCTIC_AREAS, Area
from .web import Chart, available

ARCHIVE = 'https://usicecenter.gov/File/DownloadArchive'

PRODUCTS = (
    ('28', 'Antarctic_Concentration', ANTARCTIC_AREAS),
    ('29', 'Antarctic_Stage', ANTARCTIC_AREAS),
    ('17', 'Antarctic_MarginalIceZone', ANTARCTIC_AREAS),
    ('202', 'WeddellSeaWest', {Area.WEDDELL}),
    ('201', 'WeddellSeaEast', {Area.WEDDELL}),
    ('199', 'BellingshausenSea', {Area.WEDDELL}),
    ('198', 'AmundsenSea', {Area.ROSS}),
    ('200', 'RossSea', {Area.ROSS}),
    ('203', 'WilkesLand', {Area.EAST_ANTARCTICA}),
    ('197', 'Amery', {Area.EAST_ANTARCTICA}),
)


def us_national_ice_center(days: list[date]) -> list[Chart]:
    return available([_candidates(day) for day in days])


def _candidates(day: date) -> list[Chart]:
    return [
        Chart(f'{ARCHIVE}?prd={product}{day:%m%d%Y}', f'USNIC_{day:%Y%m%d}_{name}.png', frozenset(areas))
        for product, name, areas in PRODUCTS]
