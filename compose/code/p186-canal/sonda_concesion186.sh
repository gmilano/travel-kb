#!/usr/bin/env bash
# pasada 186 -- sonda de concesion. 89-D9 aplicado: 16 grafias x 2 ramas = 32 sondas/slug.
# curl -sI es 403 en esta sesion (18.a pasada) => se usa -s -o fichero -w '%{http_code}'.
OUT="$(cd "$(dirname "$0")" && pwd)/cuerpos"
mkdir -p "$OUT"
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.txt \
LICENSE-MIT LICENSE-APACHE license license.md LICENSE.rst NOTICE COPYRIGHT UNLICENSE"
for slug in "$@"; do
  owner="${slug%%/*}"; repo="${slug##*/}"
  found=""
  for rama in main master; do
    for g in $GRAFIAS; do
      [ -n "$found" ] && break 2
      code=$(curl -s -o "$OUT/.tmp" -w '%{http_code}' --max-time 25 \
        "https://raw.githubusercontent.com/$slug/$rama/$g" 2>/dev/null)
      if [ "$code" = "200" ]; then
        mv "$OUT/.tmp" "$OUT/${owner}_${repo}__${g}"
        found="$rama/$g"
      fi
    done
  done
  if [ -n "$found" ]; then echo "  CONCESION  $slug  <- $found"; else echo "  SIN FICHERO EN 32 SONDAS  $slug"; fi
done
rm -f "$OUT/.tmp"
