#!/bin/bash
# pasada 135 -- `135-P6`. Trae ficheros de concesion por `raw.githubusercontent.com`.
#
# 🔴 `135-D1`: la PRIMERA version de este script barria `main` Y `master` como si fueran dos
# canales. NO LO SON. `raw` sirve `master` como ALIAS de la rama por defecto aunque la rama
# `master` NO EXISTA (41 de 41 repositorios medidos), y en cambio NO sirve `main` como alias
# (control positivo `Project-OSRM/osrm-backend`: `main` -> 404, `master` -> 200). El alias es
# ASIMETRICO. Barrer «x 2 ramas» duplica exactamente los repos con `main` por defecto.
# Este script RESUELVE la rama por defecto con `ls-remote` y sondea UNA sola.
# 🔴 `curl -sI` es 403 en esta flota: se mide con `-o /dev/null -w '%{http_code}'`.
DEST="$(dirname "$0")/pasada135_cuerpos"
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.md LICENSE-MIT LICENSE-APACHE NOTICE README.md"
for slug in "$@"; do
  owner="${slug%%/*}"; repo="${slug##*/}"
  # rama por defecto = la que apunta HEAD en el remoto
  branch=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null \
           | sed -n 's|^ref: refs/heads/\([^\t ]*\).*|\1|p' | head -1)
  [ -z "$branch" ] && { echo "SIN RAMA POR DEFECTO $slug"; continue; }
  for f in $SPELLINGS; do
    url="https://raw.githubusercontent.com/$slug/$branch/$f"
    code=$(curl -s -o /dev/null -w '%{http_code}' "$url")
    if [ "$code" = "200" ]; then
      out="$DEST/${owner}_${repo}__${branch}__${f}"
      curl -s "$url" -o "$out"
      echo "200 $slug $branch $f $(wc -c <"$out")B"
    fi
  done
done
