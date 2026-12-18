#!/usr/bin/env bash
# Installiert alle CDE-Modern Aurorae-Themes fuer den aktuellen User
set -euo pipefail
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/aurorae/themes"
mkdir -p "$DEST"
cd "$(dirname "$0")/build"
for t in CDE-Modern-*; do
  rm -rf "${DEST:?}/$t"; cp -r "$t" "$DEST/"; echo "installiert: $t"
done
echo "Auswahl: Systemeinstellungen > Farben & Designs > Fensterdekorationen"
