#!/usr/bin/env bash
# Collect search/repositories outcomes over a population, separating:
#   OK        .items non-empty
#   NO_INDEX  .items == []      (query valid, repo simply not in the index)
#   E422      Validation Failed (the class under study)
#   EOTHER    anything else -- recorded as itself, never as absence
set -u
while read -r slug; do
  o=$(gh api -X GET search/repositories -f q="repo:$slug" 2>&1)
  if echo "$o" | jq -e '.items' >/dev/null 2>&1; then
    n=$(echo "$o" | jq '.items|length')
    if [ "$n" = "0" ]; then printf '%s\tNO_INDEX\n' "$slug"
    else printf '%s\tOK\t%s\n' "$slug" "$(echo "$o" | jq -r '.items[0].full_name')"; fi
  elif echo "$o" | grep -q '"status": *"422"'; then printf '%s\tE422\n' "$slug"
  else printf '%s\tEOTHER\t%s\n' "$slug" "$(echo "$o" | head -1 | cut -c1-70)"; fi
done
