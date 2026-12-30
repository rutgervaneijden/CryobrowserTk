import os
from pathlib import Path
from platform import system
from subprocess import Popen


def _locate() -> Path:
    home = Path.home()
    match system():
        case 'Darwin': return home / 'Library/Caches/Cryobrowser'
        case 'Windows': return home / 'AppData/Local/Temp/Cryobrowser'
        case _: return home / '.cache/Cryobrowser'


cache_folder = _locate()


def ensure_cache_folder():
    cache_folder.mkdir(exist_ok=True, parents=True)


def clear_cache():
    for path in cache_folder.iterdir():
        if path.is_file() or path.is_symlink():
            path.unlink(missing_ok=True)


def open_cache_folder():
    ensure_cache_folder()
    match system():
        case 'Darwin': Popen(['open', str(cache_folder)])
        case 'Windows': os.startfile(cache_folder)
        case _: Popen(['xdg-open', str(cache_folder)])
