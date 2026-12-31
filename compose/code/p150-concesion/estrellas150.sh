#!/usr/bin/env bash
# 150-P5: techo de estrellas por `updated` <= 10 Y mediana de pushed_at por `stars` >= 600 dias mas vieja.
set -uo pipefail
q="$1"; tag="$2"
for ord in updated stars; do
  gh api -X GET search/repositories -f q="$q" -f sort="$ord" -f order=desc -f per_page=30 \
    --jq '.items[] | [.full_name, (.stargazers_count|tostring), .pushed_at, (.license.spdx_id//"null")] | @tsv' \
    > "lote_${tag}_${ord}.tsv" 2>/dev/null
  printf '%s/%s: %s filas\n' "$tag" "$ord" "$(wc -l < lote_${tag}_${ord}.tsv)"
done
