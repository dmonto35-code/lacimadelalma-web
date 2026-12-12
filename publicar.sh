#!/bin/sh
# Construye el sitio y lo deja en la raíz del repositorio (GitHub Pages sirve main, carpeta raíz).
set -e
cd "$(dirname "$0")"
TMP=$(mktemp -d)
python3 fuente/build.py --salida "$TMP/sitio"
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name fuente ! -name LEEME.md ! -name .gitignore ! -name publicar.sh -exec rm -rf {} +
cp -r "$TMP/sitio/." .
touch .nojekyll
rm -rf "$TMP"
echo "Listo. Revisa con git status y sube con git add -A, git commit y git push."
