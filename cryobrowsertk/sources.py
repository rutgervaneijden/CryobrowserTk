from datetime import date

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


def cryo_met_no(day: date) -> list[Chart]:
    base_url = f'https://cryo.met.no/archive/ice-service/icecharts/quicklooks/{day:%Y/%Y%m%d}/'
    return charts(base_url, lambda href: href.endswith('.png'), _met_norway_areas)


def ice_aari_aq(day: date) -> list[Chart]:
    found = []
    for provider in ('nic', 'aari'):
        base_url = f'http://ice.aari.aq/antice/{day:%Y/%m/%Y%m%d}_{provider}/'
        found += charts(
            base_url, lambda href: href.endswith(('_ct.png', '_sd.png')),
            lambda name: ANTARCTIC_AREAS)
    return found


def noaadata_apps_nsidc_org(day: date) -> list[Chart]:
    found = []
    for hemisphere, areas in (('north', frozenset({Area.ARCTIC_OCEAN})), ('south', ANTARCTIC_AREAS)):
        base_url = f'https://noaadata.apps.nsidc.org/NOAA/G02135/{hemisphere}/daily/images/{day:%Y/%m_%b}/'
        for suffix in ('conc_hires_v4.0.png', 'extn_hires_v4.0.png'):
            found += charts(
                base_url, lambda href: href[2:10] == f'{day:%Y%m%d}' and href.endswith(suffix),
                lambda name: areas)
    return found


SOURCES = {
    'cryo.met.no': cryo_met_no,
    'ice.aari.aq': ice_aari_aq,
    'noaadata.apps.nsidc.org': noaadata_apps_nsidc_org,
    'ice-glaces.ec.gc.ca': canadian_ice_service,
    'download.dmi.dk': danish_meteorological_institute,
    'usicecenter.gov': us_national_ice_center,
    'hidro.gob.ar': argentine_naval_hydrographic_service,
}

DISABLED_BY_DEFAULT = {'hidro.gob.ar'}
