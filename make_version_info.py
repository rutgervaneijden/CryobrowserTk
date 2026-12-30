import plistlib
import sys
from pathlib import Path

from cryobrowsertk.version import COMPANY, COPYRIGHT, DESCRIPTION, NAME, VERSION

WINDOWS_TEMPLATE = '''VSVersionInfo(
    ffi=FixedFileInfo(
        filevers={numbers}, prodvers={numbers}, mask=0x3f, flags=0x0,
        OS=0x40004, fileType=0x1, subtype=0x0, date=(0, 0)),
    kids=[
        StringFileInfo([StringTable('040904B0', [{strings}])]),
        VarFileInfo([VarStruct('Translation', [1033, 1200])])])
'''


def write_windows(path: Path):
    numbers = tuple(int(part) for part in (VERSION.split('.') + ['0'] * 4)[:4])
    values = {
        'CompanyName': COMPANY,
        'FileDescription': DESCRIPTION,
        'FileVersion': VERSION,
        'InternalName': NAME,
        'LegalCopyright': COPYRIGHT,
        'OriginalFilename': f'{NAME}.exe',
        'ProductName': NAME,
        'ProductVersion': VERSION,
    }
    strings = ', '.join(f'StringStruct({key!r}, {value!r})' for key, value in values.items())
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(WINDOWS_TEMPLATE.format(numbers=numbers, strings=strings), encoding='utf-8')


def update_macos(path: Path):
    info = plistlib.loads(path.read_bytes())
    info.update(
        CFBundleShortVersionString=VERSION,
        CFBundleVersion=VERSION,
        CFBundleGetInfoString=f'{NAME} {VERSION}, {COPYRIGHT}',
        NSHumanReadableCopyright=COPYRIGHT)
    path.write_bytes(plistlib.dumps(info))


if __name__ == '__main__':
    target = Path(sys.argv[1])
    if target.suffix == '.plist':
        update_macos(target)
    else:
        write_windows(target)
