#!/usr/bin/env bash
# pasada 160 - QUINTO CANAL DE DECLARACION: el flag `archived` de la API.
# Esta KB lee licencia, estrellas y pushed_at, y NUNCA ha leido `archived`.
# Se agrupan varios `repo:` en UNA consulta (medido: funciona) para no gastar cuota.
set -u
cd "$(dirname "$0")/../../.." || exit 1
LIST="$1"
n=0; batch=""
flush() {
  [ -z "$batch" ] && return
  gh api -X GET search/repositories -f q="$batch" \
    --jq '.items[] | [.full_name, (.archived|tostring), (.license.spdx_id//"null"), (.stargazers_count|tostring), ((.pushed_at//"null")[0:10])] | @tsv' 2>/dev/null
  batch=""; n=0
}
while read -r s; do
  [ -z "$s" ] && continue
  batch="$batch repo:$s"; n=$((n+1))
  [ "$n" -ge 8 ] && { flush; sleep 2; }
done < "$LIST"
flush
