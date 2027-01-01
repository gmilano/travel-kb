#!/usr/bin/env bash
set -u
cd "$(dirname "$0")" || exit 1
while read -r slug; do
  j=$(gh api -X GET search/repositories -f q="repo:$slug" --jq '.items[0] | [.pushed_at, .stargazers_count, (.license.spdx_id // "null"), (.archived|tostring)] | @tsv' 2>/dev/null)
  p=$(printf '%s' "$j" | cut -f1)
  if printf '%s' "$p" | grep -qE '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'; then
    printf '%s\tOK\t%s\n' "$slug" "$j" >> caducidad175.tsv
  else
    printf '%s\tFORMA_MALA\t%s\n' "$slug" "$(printf '%s' "$j" | tr '\n' ' ' | cut -c1-60)" >> caducidad175.tsv
  fi
  sleep 2.1
done < pendientes.txt
echo "FIN: $(wc -l < caducidad175.tsv) filas"
