from datetime import date

from .arctic_and_antarctic_research_institute import arctic_and_antarctic_research_institute
from .areas import ALL_AREAS, ANTARCTIC_AREAS, Area
from .argentine_naval_hydrographic_service import argentine_naval_hydrographic_service
from .canadian_ice_service import canadian_ice_service
from .danish_meteorological_institute import danish_meteorological_institute
from .us_national_ice_center import us_national_ice_center
from .web import Chart, charts

MET_NORWAY_AREAS = {
    ('arctic', 'general', 'whole'): {Area.ARCTIC_OCEAN, Area.EAST_GREENLAND, Area.SVALBARD},
    ('denmrk', 'denmark'): {Area.EAST_GREENLAND},
    ('fram',): {Area.EAST_GREENLAND, Area.SVALBARD},
    ('barent', 'svalb', 'isfj'): {Area.SVALBARD},
    ('baltic', 'osfj', 'oslofj'): {Area.BALTIC},
    ('adelai', 'antarc', 'bransf', 'peninsula', 'pnsula', 'sgeorg', 'south_georgia', 'wedd'): {Area.WEDDELL},
}


def _met_norway_areas(name: str) -> frozenset[Area]:
    for prefixes, areas in MET_NORWAY_AREAS.items():
        if name.startswith(prefixes):
            return frozenset(areas)
    return ALL_AREAS


def cryo_met_no(days: list[date]) -> list[Chart]:
    return charts(
        [f'https://cryo.met.no/archive/ice-service/icecharts/quicklooks/{day:%Y/%Y%m%d}/' for day in days],
        lambda href: href.endswith('.png'), _met_norway_areas)


def ice_aari_aq(days: list[date]) -> list[Chart]:
    return charts(
        [f'http://ice.aari.aq/antice/{day:%Y/%m/%Y%m%d}_{provider}/' for day in days for provider in ('nic', 'aari')],
        lambda href: href.endswith(('_ct.png', '_sd.png')), lambda name: ANTARCTIC_AREAS)


def noaadata_apps_nsidc_org(days: list[date]) -> list[Chart]:
    stamps = {f'{day:%Y%m%d}' for day in days}
    months = dict.fromkeys(f'{day:%Y/%m_%b}' for day in days)
    return charts(
        [f'https://noaadata.apps.nsidc.org/NOAA/G02135/{hemisphere}/daily/images/{month}/'
            for hemisphere in ('north', 'south') for month in months],
        lambda href: href[2:10] in stamps and href.endswith(('conc_hires_v4.0.png', 'extn_hires_v4.0.png')),
        lambda name: frozenset({Area.ARCTIC_OCEAN}) if name.startswith('N') else ANTARCTIC_AREAS)


SOURCES = {
    'cryo.met.no': cryo_met_no,
    'ice.aari.aq': ice_aari_aq,
    'wdc.aari.ru': arctic_and_antarctic_research_institute,
    'noaadata.apps.nsidc.org': noaadata_apps_nsidc_org,
    'ice-glaces.ec.gc.ca': canadian_ice_service,
    'download.dmi.dk': danish_meteorological_institute,
    'usicecenter.gov': us_national_ice_center,
    'hidro.gob.ar': argentine_naval_hydrographic_service,
}

DISABLED_BY_DEFAULT = {'hidro.gob.ar'}
