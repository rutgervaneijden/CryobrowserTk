#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/python -c 'import tkinter'
.venv/bin/python -m pip install -r requirements.txt pyinstaller

.venv/bin/python -m PyInstaller \
    --noconfirm \
    --clean \
    --onefile \
    --windowed \
    --name CryobrowserTk \
    --hidden-import PIL._tkinter_finder \
    --exclude-module readline \
    --specpath build \
    CryobrowserTk.py
