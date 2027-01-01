#!/usr/bin/env bash
# pasada 175 -- 175-P2. pushed_at via gh api search/repositories.
# CONTROL DE FORMA OBLIGATORIO (sellado): sin el, 174-D4 conto HTTP 422 como aciertos.
set -u
cd "$(dirname "$0")" || exit 1
OUT=caducidad175.tsv
: > "$OUT"
while read -r slug; do
  j=$(gh api -X GET search/repositories -f q="repo:$slug" --jq '.items[0] | [.pushed_at, .stargazers_count, (.license.spdx_id // "null"), (.archived|tostring)] | @tsv' 2>/dev/null)
  p=$(printf '%s' "$j" | cut -f1)
  # CONTROL DE FORMA: solo un ISO-8601 Z cuenta como exito
  if printf '%s' "$p" | grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'; then
    printf '%s\tOK\t%s\n' "$slug" "$j" >> "$OUT"
  else
    printf '%s\tFORMA_MALA\t%s\n' "$slug" "$(printf '%s' "$j" | tr '\n' ' ' | cut -c1-60)" >> "$OUT"
  fi
  sleep 2.2
done < muestra175_n200.txt
echo "FIN"
