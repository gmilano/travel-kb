#!/usr/bin/env bash
# Lector de familia CORREGIDO (148-D2): frontera de palabra + ORDEN DE PRIORIDAD.
# El vocabulario es el SELLADO; lo que cambia es el MODO DE COINCIDENCIA, que era el roto.
set -uo pipefail
read_fam() {
  f="$1"
  # orden: las familias cuyo nombre CONTIENE a otra van primero (AGPL antes que GPL, etc.)
  for fam in 'Creative Commons' 'CC0' 'CC-BY' 'ODbL' 'EUPL' 'Affero' 'AGPL' 'LGPL' 'GPL' \
             'Apache' 'BSD' 'MPL' 'Mozilla' 'Unlicense' 'ISC' 'Boost' 'MIT' 'Proprietary' \
             'Todos os direitos reservados' 'Todos los derechos reservados' 'All rights reserved'; do
    if grep -qwiF -- "$fam" "$f"; then echo "$fam"; return; fi
  done
  echo "SIN_FAMILIA"
}
while IFS=$'\t' read -r slug br st sp bytes old; do
  [ "$st" = "GRANT" ] || continue
  tmp=$(mktemp)
  curl -s -o "$tmp" --max-time 25 "https://raw.githubusercontent.com/$slug/$br/$sp"
  new=$(read_fam "$tmp")
  flag="="; [ "$(echo "$old" | tr 'a-z' 'A-Z')" = "$(echo "$new" | tr 'a-z' 'A-Z')" ] || flag="CORREGIDA"
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$bytes" "$old" "$new" "$flag" "$sp"
  rm -f "$tmp"
done < concesion148.tsv > familias148.tsv
echo "=== familias corregidas ==="; awk -F'\t' '{c[$4]++} END{for(k in c) print c[k]"\t"k}' familias148.tsv | sort -nr
echo "=== filas que cambiaron ==="; awk -F'\t' '$5=="CORREGIDA"' familias148.tsv
echo "--- total leidas:"; wc -l < familias148.tsv
