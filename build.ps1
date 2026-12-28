# Builds the ZIP for people without Python. Needs Python 3.11 or newer.
# Run: powershell -ExecutionPolicy Bypass -File build.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$py = '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { py -3 -m venv .venv }
& $py -m pip install -q --disable-pip-version-check pyinstaller==6.22.3
if ($LASTEXITCODE) { throw 'pip failed' }
& $py -B -W ignore tests\test_phone_backup.py
if ($LASTEXITCODE) { throw 'tests failed' }
& $py -m PyInstaller --noconfirm --clean --log-level WARN --onedir --console --name phone_backup --distpath build\dist --workpath build\work --specpath build phone_backup.py
if ($LASTEXITCODE) { throw 'PyInstaller failed' }
Copy-Item LICENSE, README.md, README.ro.md build\dist\phone_backup
& $py -c "import shutil; shutil.make_archive('build/AndroidPhotoBackup', 'zip', 'build/dist')"
Get-Item build\AndroidPhotoBackup.zip | Select-Object Name, Length
