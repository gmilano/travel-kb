#!/bin/bash
# 181-P4 -- sondeo del FICHERO DE CONCESION (no del manifiesto) para los 102 slugs
# sin declaracion en manifiesto. Barrido de 10 grafias x 2 ramas, corte al primer acierto.
# 89-D9 de retail: LICENCE (britanica) y COPYING estaban fuera de una sonda de 4 grafias.
# Patron 305: curl -s -o FICHERO -w '%{http_code}', NUNCA curl -sI (devuelve el 200 del proxy).
set -u
POB="$(dirname "$0")/poblacion181.txt"
OUT="$(dirname "$0")/concesion181.tsv"
LOG="$(dirname "$0")/sondeo181.log"
TMP="$(mktemp -d)"
: > "$OUT"; : > "$LOG"
GRAFIAS="LICENSE LICENSE.md LICENCE LICENCE.md LICENSE.txt COPYING COPYING.md license LICENSE-MIT NOTICE"
sonda() {
  slug="$1"; hit=0
  for rama in main master; do
    for g in $GRAFIAS; do
      f="$TMP/$$.body"
      code=$(curl -s -o "$f" -w '%{http_code}' --max-time 15 \
             "https://raw.githubusercontent.com/$slug/$rama/$g" 2>/dev/null)
      echo "$slug	$rama	$g	$code" >> "$LOG"
      if [ "$code" = "200" ]; then
        bytes=$(wc -c < "$f" | tr -d ' ')
        prim=$(head -c 400 "$f" | tr '\n\t' '  ' | sed 's/  */ /g' | cut -c1-160)
        printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$g" "$bytes" "$prim" >> "$OUT"
        hit=1; break
      fi
    done
    [ "$hit" = 1 ] && break
  done
  [ "$hit" = 0 ] && printf '%s\t-\tSIN_FICHERO\t0\t-\n' "$slug" >> "$OUT"
}
export -f sonda; export TMP GRAFIAS OUT LOG
n=0
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  n=$((n+1))
  sonda "$slug"
done < "$POB"
echo "sondeados=$n" >&2
rm -rf "$TMP"
