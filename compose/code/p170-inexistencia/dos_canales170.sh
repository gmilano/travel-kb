#!/usr/bin/env bash
# 170-P1: two channels over slugs carrying a non-existence verdict.
# Channel 1: raw.githubusercontent over 2 branches x 8 spellings (16 probes/slug)
# Channel 2: search/repositories by NAME with the owner loose
# FORBIDDEN as existence channels: git ls-remote, HTTP code of github.com/{slug}  (167-D4)
set -u
RAMAS="main master"
ARCH="README.md readme.md LICENSE LICENSE.md package.json .gitignore index.js requirements.txt"
printf 'slug\tcanal1_raw_200\tcanal1_total\tcanal2_total_count\tcanal2_mismo_slug\n'
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  ok=0; tot=0
  for r in $RAMAS; do for a in $ARCH; do
    code=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$r/$a" 2>/dev/null)
    tot=$((tot+1)); [ "$code" = "200" ] && ok=$((ok+1))
  done; done
  name=${slug#*/}
  j=$(gh api -X GET search/repositories -f q="$name in:name" -f per_page=100 2>/dev/null)
  tc=$(printf '%s' "$j" | jq -r 'if type=="object" and has("total_count") then .total_count else "ERROR" end' 2>/dev/null)
  mismo=$(printf '%s' "$j" | jq -r --arg s "$slug" 'if type=="object" and has("items") then ([.items[]?.full_name] | map(ascii_downcase) | index($s|ascii_downcase) | if .==null then "no" else "SI" end) else "ERROR" end' 2>/dev/null)
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$ok" "$tot" "${tc:-ERROR}" "${mismo:-ERROR}"
  sleep 2
done
