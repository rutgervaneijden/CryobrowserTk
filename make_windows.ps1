$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot

$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'

if (-not (Test-Path $python)) {
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

& $python -m pip install -r requirements.txt pyinstaller
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

& $python make_version_info.py build\version_info.txt
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

& $python -m PyInstaller `
    --noconfirm `
    --clean `
    --onefile `
    --windowed `
    --name CryobrowserTk `
    --icon (Join-Path $PSScriptRoot 'CryobrowserTk.ico') `
    --version-file (Join-Path $PSScriptRoot 'build\version_info.txt') `
    --hidden-import PIL._tkinter_finder `
    --specpath build `
    CryobrowserTk.py
exit $LASTEXITCODE
