#!/usr/bin/env bash
# Pasada 145 — Serie de ruido #84. Aguja: `turismo` (castellano).
# Cabeza viva #83 (la 144). El maximo `#NNN` de los .md es #245 y NO es la cabeza: es la
# numeracion ABANDONADA de las pasadas 76-77 publicada en la misma forma (obligacion 124).
# Proposito: dar POBLACION a la nominacion 8 (espanol y portugues en FAM), cuarta pasada pedida
# sin poblacion. No se puede predecir sobre un conjunto que nadie ha enumerado.
set -u
for aguja in turismo viagem "travel agent"; do
  n=$(gh api -X GET search/repositories -f q="$aguja" -f per_page=1 --jq '.total_count' 2>/dev/null)
  echo "aguja='$aguja'  total_count=${n:-ERROR}"
done
echo
echo "=== 30 primeros de 'turismo', con licencia que declara la API y owner ==="
gh api -X GET search/repositories -f q='turismo' -f sort=stars -f order=desc -f per_page=30 \
  --jq '.items[] | [.full_name, (.stargazers_count|tostring), (.license.spdx_id // "null"), .language // "-"] | @tsv' 2>/dev/null
