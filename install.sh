#!/usr/bin/env bash
# Installs all CDE Modern Aurorae themes for the current user
set -euo pipefail
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/aurorae/themes"
mkdir -p "$DEST"
cd "$(dirname "$0")/build"
for t in CDE-Modern-*; do
  rm -rf "${DEST:?}/$t"; cp -r "$t" "$DEST/"; echo "installed: $t"
done
echo "Select one in: System Settings > Colors & Themes > Window Decorations"
