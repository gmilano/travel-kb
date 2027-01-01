#!/usr/bin/env bash
# pasada 175 -- 175-P3. Ocupacion (no cabeza) de la serie de ruido en los 8 ficheros
# de contenido. Distingue EMISION de REFERENCIA: solo cuenta "serie de ruido #N".
set -u
cd "$(dirname "$0")/../../.." || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for f in $FICHEROS; do
  grep -inoE 'serie de ruido[^0-9#]{0,4}#[0-9]+' "$f" 2>/dev/null \
    | sed -E "s#^([0-9]+):.*#\1#;s#^#$f:#" > /dev/null
  grep -inE 'serie de ruido[^0-9#]{0,4}#[0-9]+' "$f" 2>/dev/null | while IFS=: read -r ln rest; do
    echo "$rest" | grep -oiE 'serie de ruido[^0-9#]{0,4}#[0-9]+' | grep -oE '[0-9]+$' | while read -r id; do
      printf '%s\t%s\t%s\n' "$id" "$f" "$ln"
    done
  done
done | sort -n -k1,1
