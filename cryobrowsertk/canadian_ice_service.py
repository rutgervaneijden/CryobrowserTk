from datetime import date

from .areas import Area
from .web import Chart, available

ARCHIVE = 'https://ice-glaces.ec.gc.ca/www_archive'

REGIONS = (
    ('02', 'sc', 'WIS33', 'DavisStrait', {Area.WEST_GREENLAND}),
    ('02', 'sc', 'WIS34', 'BaffinBay', {Area.WEST_GREENLAND}),
    ('02', 'sc', 'WIS35', 'ApproachesToResolute', {Area.CANADIAN_ARCTIC}),
    ('03', 'sc', 'WIS29', 'HudsonStrait', {Area.HUDSON_BAY}),
    ('03', 'sc', 'WIS30', 'SouthernHudsonBay', {Area.HUDSON_BAY}),
    ('03', 'sc', 'WIS31', 'NorthernHudsonBay', {Area.HUDSON_BAY}),
    ('03', 'sc', 'WIS32', 'FoxeBasin', {Area.HUDSON_BAY}),
    ('06', 'sc', 'WIS26', 'LabradorCoast', {Area.EASTERN_CANADA}),
    ('06', 'sc', 'WIS27', 'Newfoundland', {Area.EASTERN_CANADA}),
    ('04', 'sc', 'WIS28', 'GulfOfStLawrence', {Area.EASTERN_CANADA}),
    ('07', 'sc', 'WIS36', 'Eureka', {Area.CANADIAN_ARCTIC}),
    ('08', 'sc', 'WIS38', 'QueenMaud', {Area.CANADIAN_ARCTIC}),
    ('08', 'sc', 'WIS39', 'AmundsenGulf', {Area.CANADIAN_ARCTIC}),
    ('01', 'sc', 'WIS40', 'AlaskanCoast', {Area.ALASKA}),
    ('01', 'sc', 'WIS41', 'BeringStrait', {Area.ALASKA}),
    ('15', 'sc', 'WIS47', 'CanadaBasin', {Area.ARCTIC_OCEAN}),
    ('15', 'sc', 'WIS50', 'ArcticOcean', {Area.ARCTIC_OCEAN}),
    ('15', 'sc', 'WIS51', 'NorthPole', {Area.ARCTIC_OCEAN}),
    ('05', 'scn', 'NAIS25E', 'EasternGreatLakes', {Area.GREAT_LAKES}),
    ('05', 'scn', 'NAIS25W', 'WesternGreatLakes', {Area.GREAT_LAKES}),
    ('11', 'sc', 'WIS55', 'EasternArcticWeekly', {Area.WEST_GREENLAND, Area.CANADIAN_ARCTIC}),
    ('10', 'sc', 'WIS56', 'WesternArcticWeekly', {Area.CANADIAN_ARCTIC, Area.ALASKA}),
    ('09', 'sc', 'WIS54', 'HudsonBayWeekly', {Area.HUDSON_BAY}),
    ('12', 'sc', 'WIS57', 'EasternCoastWeekly', {Area.EASTERN_CANADA}),
    ('13', 'sc', 'WIS58', 'GreatLakesWeekly', {Area.GREAT_LAKES}),
)

VARIANTS = (('CT', 'Concentration'), ('SD', 'Stage'))


def canadian_ice_service(days: list[date]) -> list[Chart]:
    return available([_candidates(day) for day in days])


def _candidates(day: date) -> list[Chart]:
    return [
        Chart(
            f'{ARCHIVE}/AOI_{folder}/Charts/{prefix}_a{folder}_{day:%Y%m%d}_{code}{suffix}.gif',
            f'CIS_{day:%Y%m%d}_{region}_{variant}.gif',
            frozenset(areas))
        for folder, prefix, code, region, areas in REGIONS
        for suffix, variant in VARIANTS]
