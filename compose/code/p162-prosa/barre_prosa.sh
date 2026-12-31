#!/usr/bin/env bash
# 162-P5. Barre `archived` sobre los slugs que sólo viven en PROSA.
# Incluye `fork:true`: el censo de la 161 omitió los forks sin saberlo (162-D2).
# Agrupa 8 `repo:` por consulta. Comprueba la FORMA de la respuesta (162-D1).
IN="$1"; n=0; q=""
flush() {
  [ -z "$q" ] && return
  gh api -X GET search/repositories -f q="$q fork:true" -f per_page=100 \
    --jq '.items[]|[.full_name,.fork,.archived,.stargazers_count,.pushed_at[0:10],(.license.spdx_id//"null")]|@tsv' 2>/dev/null \
    | grep -P '\t(true|false)\t'
  q=""; n=0; sleep 2
}
while read -r s; do
  [ -z "$s" ] && continue
  q="$q repo:$s"; n=$((n+1))
  [ "$n" -ge 8 ] && flush
done < "$IN"
flush
