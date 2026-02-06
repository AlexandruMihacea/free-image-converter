# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['/Users/mihaceaalexandru/Desktop/converterImg/convert_images_gui.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[],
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
    name='Converter Imagini',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['/Users/mihaceaalexandru/Desktop/converterImg/icon.icns'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Converter Imagini',
)
app = BUNDLE(
    coll,
    name='Converter Imagini.app',
    icon='/Users/mihaceaalexandru/Desktop/converterImg/icon.icns',
    bundle_identifier=None,
)
