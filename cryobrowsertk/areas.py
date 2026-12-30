from enum import StrEnum


class Area(StrEnum):
    ARCTIC_OCEAN = 'Arctic Ocean'
    WEST_GREENLAND = 'West Greenland'
    EAST_GREENLAND = 'East Greenland'
    SVALBARD = 'Svalbard & Barents'
    BALTIC = 'Baltic & Oslofjord'
    CANADIAN_ARCTIC = 'Canadian Arctic'
    HUDSON_BAY = 'Hudson Bay'
    EASTERN_CANADA = 'Eastern Canada'
    GREAT_LAKES = 'Great Lakes'
    ALASKA = 'Alaska & Bering'
    WEDDELL = 'Weddell & Peninsula'
    ROSS = 'Ross & Amundsen'
    EAST_ANTARCTICA = 'East Antarctica'


ALL_AREAS = frozenset(Area)
ANTARCTIC_AREAS = frozenset({Area.WEDDELL, Area.ROSS, Area.EAST_ANTARCTICA})
ARCTIC_AREAS = ALL_AREAS - ANTARCTIC_AREAS
