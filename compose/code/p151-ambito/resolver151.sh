#!/bin/bash
# 151-P4/P6: resuelve NOMBRE -> SLUG con search/repositories.
# gh api repos/{slug} da 403 en esta sesion (ligada a sus repos); search/repositories SI funciona.
q="$1"
gh api -X GET search/repositories -f q="$q" -f per_page=5 \
  --jq '.items[] | [.full_name, (.license.spdx_id // "null"), .stargazers_count, (.pushed_at|split("T")[0]), ((.description // "-")|.[0:110])] | @tsv' 2>&1 | head -5
