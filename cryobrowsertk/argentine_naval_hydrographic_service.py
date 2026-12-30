from datetime import date

from .areas import Area
from .web import Chart, available

ARCHIVE = 'https://www.hidro.gob.ar/ArchivosUp/Glacio'
WORKERS = 3

ZONES = (
    ('ZONA1', 'DrakePassage'),
    ('ZONA2', 'SouthOrkneyIslands'),
    ('ZONA4', 'PeninsulaWest'),
    ('ZONA5', 'MargueriteBay'),
    ('ZONA6', 'ErebusAndTerrorGulf'),
    ('ZONA7', 'WeddellSea'),
    ('ZONA8', 'WeddellSeaNorthWest'),
    ('ZONA9', 'WeddellSeaSouth'),
    ('T10', 'Icebergs'),
)


def argentine_naval_hydrographic_service(days: list[date]) -> list[Chart]:
    return available([_candidates(day) for day in days], WORKERS)


def _candidates(day: date) -> list[Chart]:
    return [
        Chart(f'{ARCHIVE}/{day:%Y%m%d}_{code}.jpg', f'SHN_{day:%Y%m%d}_{name}.jpg', frozenset({Area.WEDDELL}))
        for code, name in ZONES]
