# -*- mode: python ; coding: utf-8 -*-

from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files, collect_submodules, copy_metadata

ROOT_DIR = Path(SPECPATH).resolve()

datas = [
    (str(ROOT_DIR / "files" / "config.json"), "files"),
    (str(ROOT_DIR / "files" / "locale"), "files/locale"),
    (str(ROOT_DIR / "files" / "sounds"), "files/sounds"),
]
datas += copy_metadata("105-game")
datas += collect_data_files("pyfiglet")

hiddenimports = collect_submodules("textual") + [
    "game_105._build_info",
]

a = Analysis(
    [str(ROOT_DIR / "src" / "game_105" / "__main__.py")],
    pathex=[str(ROOT_DIR / "src")],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="105-game",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="105-game",
)
