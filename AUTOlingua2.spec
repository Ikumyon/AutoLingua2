# -*- mode: python ; coding: utf-8 -*-
import json
import sys
from pathlib import Path
from PyInstaller.utils.hooks import collect_data_files, collect_submodules
import PySide6

linux_ime_binaries = []
linux_ime_datas = []
if sys.platform == 'linux':
    sys.path.insert(0, str(Path('.github').resolve()))
    from linux_fcitx import prepare, verify
    linux_ime_binaries, linux_ime_datas, linux_ime_sdk = prepare()

version_info = None
if sys.platform == 'win32':
    from PyInstaller.utils.win32.versioninfo import FixedFileInfo, StringFileInfo, StringStruct, StringTable, VSVersionInfo
    app_version = Path('VERSION').read_text(encoding='utf-8').strip()
    version_parts = tuple(int(part) for part in app_version.split('.'))
    if len(version_parts) != 3:
        raise ValueError('VERSION must contain major.minor.patch')
    version_info = VSVersionInfo(
        ffi=FixedFileInfo(filevers=version_parts + (0,), prodvers=version_parts + (0,)),
        kids=[StringFileInfo([StringTable('040904B0', [
            StringStruct('FileVersion', app_version),
            StringStruct('ProductVersion', app_version),
        ])])],
    )

lrelease_binary = next(Path(PySide6.__file__).parent.glob('lrelease*'))
if not Path('assets/chat/index.html').is_file():
    raise RuntimeError('Build the chat frontend first: cd web && npm run build')

sys.path.insert(0, str(Path('src').resolve()))
sys.path.insert(0, str(Path('.').resolve()))
ui_imports = []
for ui_file in sorted(Path('ui').rglob('*.ui')):
    generated = ui_file.with_suffix('.py')
    if not generated.is_file():
        raise RuntimeError(f'UI module has not been generated: {generated}')
    ui_imports.append('.'.join(generated.with_suffix('').parts))

plugin_datas = []
plugin_imports = []
for manifest in sorted(Path('src/autolingua2/plugins').glob('*/manifest.json')):
    package = 'autolingua2.plugins.' + manifest.parent.name
    data = json.loads(manifest.read_text(encoding='utf-8'))
    plugin_datas += collect_data_files(package)
    if data.get('kind', 'python') == 'python':
        plugin_imports += collect_submodules(package)

a = Analysis(
    ['main.py'],
    pathex=['src', '.', 'build/native'],
    binaries=[(str(lrelease_binary), 'PySide6')] + linux_ime_binaries,
    datas=[('VERSION', '.'), ('assets/images/app.ico', 'assets/images'),
           ('assets/images/app.png', 'assets/images'), ('assets/images/app.svg', 'assets/images'),
           ('assets/i18n', 'assets/i18n'), ('assets/chat', 'assets/chat')]
          + plugin_datas + linux_ime_datas,
    hiddenimports=['autolingua2_native'] + ui_imports + plugin_imports,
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
    name='autolingua2_core',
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
    icon='assets/images/app.ico',
    version=version_info,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='core',
)
if sys.platform == 'linux':
    verify(Path(DISTPATH) / 'core', linux_ime_sdk)
