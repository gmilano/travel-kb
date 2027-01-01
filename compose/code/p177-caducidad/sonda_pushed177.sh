#!/usr/bin/env bash
# pasada 177 -- 177-P1. pushed_at via gh api search/repositories.
# CONTROL DE FORMA OBLIGATORIO (sellado): solo un ISO-8601 Z cuenta como exito.
# 176-D6: FORMA_MALA no es diagnostico -> se guarda el cuerpo para separar causas luego.
set -u
cd "$(dirname "$0")" || exit 1
OUT=caducidad177.tsv
: > "$OUT"
n=0
while read -r slug; do
  [ -z "$slug" ] && continue
  n=$((n+1))
  j=$(gh api -X GET search/repositories -f q="repo:$slug" --jq '.items[0] | [.pushed_at, .stargazers_count, (.license.spdx_id // "null"), (.archived|tostring), .full_name] | @tsv' 2>&1)
  p=$(printf '%s' "$j" | cut -f1)
  if printf '%s' "$p" | grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'; then
    printf '%s\tOK\t%s\n' "$slug" "$j" >> "$OUT"
  else
    printf '%s\tFORMA_MALA\t%s\n' "$slug" "$(printf '%s' "$j" | tr '\n\t' '  ' | cut -c1-90)" >> "$OUT"
  fi
  sleep 2.0
done < muestra177_n290.txt
echo "FIN: $(wc -l < "$OUT") filas de $n sorteados"
