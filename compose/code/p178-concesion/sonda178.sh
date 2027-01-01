#!/usr/bin/env bash
# pasada 178 -- 178-P3. Leer la CONCESION DEL FICHERO en los dos `NOASSERTION`.
# `NOASSERTION` NO es «sin licencia»: es que la API no reconocio el fichero.
# 89-D9: cuatro grafias NO son evidencia de ausencia. Aqui 22 grafias x 2 ramas.
# `curl -sI` es 403 en este entorno (16 pasadas): se usa -o /dev/null -w '%{http_code}'.
set -u
cd "$(dirname "$0")" || exit 1
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md
license.txt licence licence.txt COPYING COPYING.txt COPYRIGHT NOTICE LICENSE-MIT
LICENSE-APACHE MIT-LICENSE MIT-LICENSE.txt LICENSE.rst UNLICENSE LICENSE-2.0.txt"
OUT=concesion178.tsv
printf 'repo\trama\tgrafia\thttp\tbytes\tprimera_linea\n' > "$OUT"
for REPO in LetsFG/LetsFG ipea/gtfstools; do
  for RAMA in main master; do
    for G in $GRAFIAS; do
      U="https://raw.githubusercontent.com/$REPO/$RAMA/$G"
      C=$(curl -s -o /tmp/g.$$ -w '%{http_code}' --max-time 20 "$U" 2>/dev/null)
      if [ "$C" = "200" ]; then
        B=$(wc -c < /tmp/g.$$ | tr -d ' ')
        L=$(head -1 /tmp/g.$$ | tr -d '\r' | cut -c1-90)
        printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$REPO" "$RAMA" "$G" "$C" "$B" "$L" >> "$OUT"
      fi
      rm -f /tmp/g.$$
    done
  done
done
echo "=== FICHEROS DE CONCESION HALLADOS ==="
cat "$OUT"
