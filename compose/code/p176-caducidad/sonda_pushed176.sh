#!/usr/bin/env bash
# pasada 176 -- 176-P4. pushed_at via gh api search/repositories.
# CONTROL DE FORMA OBLIGATORIO (sellado): solo un ISO-8601 Z cuenta como exito.
set -u
cd "$(dirname "$0")" || exit 1
OUT=caducidad176.tsv
: > "$OUT"
while read -r slug; do
  [ -z "$slug" ] && continue
  j=$(gh api -X GET search/repositories -f q="repo:$slug" --jq '.items[0] | [.pushed_at, .stargazers_count, (.license.spdx_id // "null"), (.archived|tostring)] | @tsv' 2>/dev/null)
  p=$(printf '%s' "$j" | cut -f1)
  if printf '%s' "$p" | grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'; then
    printf '%s\tOK\t%s\n' "$slug" "$j" >> "$OUT"
  else
    printf '%s\tFORMA_MALA\t%s\n' "$slug" "$(printf '%s' "$j" | tr '\n' ' ' | cut -c1-60)" >> "$OUT"
  fi
  sleep 2.0
done < muestra176_n204.txt
echo "FIN: $(wc -l < "$OUT") filas"
