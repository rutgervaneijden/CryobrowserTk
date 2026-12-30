#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt pyinstaller

.venv/bin/python -m PyInstaller \
    --noconfirm \
    --clean \
    --windowed \
    --name CryobrowserTk \
    --icon "$PWD/CryobrowserTk.icns" \
    --osx-bundle-identifier org.cryobrowsertk.CryobrowserTk \
    --hidden-import PIL._tkinter_finder \
    --specpath build \
    CryobrowserTk.py

.venv/bin/python make_version_info.py dist/CryobrowserTk.app/Contents/Info.plist
codesign --force --deep --sign - dist/CryobrowserTk.app
touch dist/CryobrowserTk.app

rm -rf build/dmg dist/CryobrowserTk.dmg
mkdir -p build/dmg
ditto dist/CryobrowserTk.app build/dmg/CryobrowserTk.app

create-dmg \
    --volname CryobrowserTk \
    --window-size 540 380 \
    --icon-size 96 \
    --icon CryobrowserTk.app 140 170 \
    --app-drop-link 400 170 \
    dist/CryobrowserTk.dmg \
    build/dmg
