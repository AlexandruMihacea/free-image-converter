#!/bin/bash
# Construiește aplicația .app cu PyInstaller și o copiază pe Desktop.
# Rulează: ./build_app.sh

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo "Verificare PyInstaller..."
if ! python3 -c "import PyInstaller" 2>/dev/null; then
    echo "Instalare PyInstaller..."
    pip3 install pyinstaller
fi

echo "Generare icon (icon.icns)..."
python3 make_icon.py 2>/dev/null || true

ICON_ARG=""
if [[ -f "icon.icns" ]]; then
    ICON_ARG="--icon icon.icns"
fi

echo "Construire aplicație .app..."
rm -rf build dist
python3 -m PyInstaller \
    --windowed \
    --name "Converter Imagini" \
    $ICON_ARG \
    convert_images_gui.py

APP_PATH="dist/Converter Imagini.app"
if [[ -d "$APP_PATH" ]]; then
    cp -r "$APP_PATH" "$HOME/Desktop/"
    echo "Copiat pe Desktop: $HOME/Desktop/Converter Imagini.app"
else
    echo "Nu s-a găsit $APP_PATH"
    exit 1
fi
