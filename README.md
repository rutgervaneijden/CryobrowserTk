# CryobrowserTk

A desktop app for browsing sea ice charts from national ice services in the Arctic and Antarctic. Pick a date, and the app finds the available charts, downloads them and lets you zoom in on the details.

It is written in Python with tkinter and runs on macOS, Windows and Linux.

> **Not for navigation.** The charts are shown for information only. For navigation, use the official products of the ice services themselves.

## Features

- Charts from eight sources in one window
- Filtering by Arctic and Antarctic zone, with the number of charts per zone
- An option to show the most recent version of each chart from the two weeks up to the selected date, because many charts are not published every day
- Zooming and panning
- A local cache, so each chart is downloaded only once

## Sources

| Source | Organization | Coverage |
|---|---|---|
| [cryo.met.no](https://cryo.met.no) | Norwegian Meteorological Institute | European Arctic and Baltic; Antarctic Peninsula and Weddell Sea in season |
| [ice.aari.aq](http://ice.aari.aq) | AARI, US National Ice Center and Norwegian Meteorological Institute | Antarctica |
| [wdc.aari.ru](http://wdc.aari.ru/datasets/) | Arctic and Antarctic Research Institute (AARI), Russia | Whole Arctic and the Northern Sea Route |
| [noaadata.apps.nsidc.org](https://noaadata.apps.nsidc.org/NOAA/G02135/) | National Snow and Ice Data Center | Arctic and Antarctic, from satellite data |
| [ice-glaces.ec.gc.ca](https://ice-glaces.ec.gc.ca) | Canadian Ice Service | Canadian Arctic, Baffin Bay, Hudson Bay, eastern Canada, Great Lakes, Alaska |
| [download.dmi.dk](https://download.dmi.dk/public/ICESERVICE/ICECHARTS/) | Danish Meteorological Institute | Greenland |
| [usicecenter.gov](https://usicecenter.gov) | US National Ice Center | Antarctica |
| [hidro.gob.ar](https://www.hidro.gob.ar/smara/glacio/sglaciologica.asp) | Servicio de Hidrografía Naval, Argentina | Antarctic Peninsula and Weddell Sea |

`hidro.gob.ar` is off by default. Its terms do not allow its charts to be used in other software without permission.

## Running from source

You need Python 3.11 or later with tkinter. On Debian and Ubuntu, install tkinter with `sudo apt install python3-tk python3-venv`.

On macOS and Linux:

```sh
git clone https://github.com/rutgervaneijden/CryobrowserTk.git
cd CryobrowserTk
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python CryobrowserTk.py
```

On Windows:

```powershell
git clone https://github.com/rutgervaneijden/CryobrowserTk.git
cd CryobrowserTk
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python CryobrowserTk.py
```

## Using the app

The full user manual is in the app itself, under **Help > User manual**. In short:

1. Click a date to fetch its charts.
2. Untick the sources and zones you do not need. This also makes fetching faster.
3. Click a thumbnail to open the chart.

| Action | Mouse | macOS | Windows and Linux |
|---|---|---|---|
| Zoom in or out | Scroll | ⌘ = / ⌘ - | Ctrl = / Ctrl - |
| Fit to window | Double-click | ⌘ 0 | Ctrl 0 |
| Actual size | Double-click again | ⌘ 1 | Ctrl 1 |
| Move around | Drag | | |

Downloaded charts stay in the cache until you clear it:

- **macOS:** clear the cache under **CryobrowserTk > Settings**, or see the files with **File > Open cache folder**.
- **Windows and Linux:** clear the cache under **Tools > Options**, or see the files with **Tools > Open cache folder**.

## Building

PyInstaller builds only for the system it runs on, so run each script on its own platform. The result is placed in `dist`.

| Platform | Command | Result | Also needed |
|---|---|---|---|
| macOS | `./make_macos.sh` | `CryobrowserTk.app` and `CryobrowserTk.dmg` | [create-dmg](https://github.com/create-dmg/create-dmg) |
| Windows | `.\make_windows.ps1` | `CryobrowserTk.exe` | |
| Linux | `./make_linux.sh` | `CryobrowserTk` | On Debian and Ubuntu: `binutils` and the `libpython3` package for your Python version |

The version number is set in [cryobrowsertk/version.py](cryobrowsertk/version.py).

## Chart rights

The charts belong to the organizations that publish them and are not part of this project. Check the terms of each source before you reuse or redistribute its charts.
