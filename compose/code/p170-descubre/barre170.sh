#!/usr/bin/env bash
# 170-P6: discovery over CLEAN terms (169-P4: `transit` 73% poisoned, `airline` 39%, `travel` 21%;
# `hospitality` is the one single-word term with no other domain to declare).
# Health floor applied IN THE QUERY: >=50 stars, pushed in the last 12 months, not archived.
set -u
: > crudo.tsv
while IFS= read -r q; do
  [ -z "$q" ] && continue
  gh api -X GET search/repositories -f q="$q stars:>=50 pushed:>=2026-01-01 archived:false" -f sort=stars -f per_page=40 2>/dev/null \
  | jq -r --arg q "$q" 'if type=="object" and has("items") then .items[]? | [$q,.full_name,(.stargazers_count|tostring),.pushed_at,(.archived|tostring),.default_branch,(.license.spdx_id//"null"),((.description//"")|gsub("[\t\n]";" "))] | @tsv else empty end' >> crudo.tsv
  sleep 3
done < terminos.txt
wc -l < crudo.tsv
