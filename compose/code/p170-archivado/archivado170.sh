#!/usr/bin/env bash
# 170-P4: API `archived` vs the README's own words, over the 50 head rows.
# 168-D4: normalise with tr '\n' ' ' BEFORE looking for any phrase.
# 168-D5: \b mandatory on short terms.
set -u
printf 'slug\tapi_archived\tstars\tpushed_at\trama\treadme\tlengua_de_archivo\n'
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  j=$(gh api -X GET search/repositories -f q="repo:$slug" 2>/dev/null)
  arch=$(printf '%s' "$j" | jq -r 'if type=="object" and (.items|length)>0 then (.items[0].archived|tostring) else "SIN_FILA" end' 2>/dev/null)
  st=$(printf '%s' "$j" | jq -r 'if type=="object" and (.items|length)>0 then (.items[0].stargazers_count|tostring) else "-" end' 2>/dev/null)
  pu=$(printf '%s' "$j" | jq -r 'if type=="object" and (.items|length)>0 then .items[0].pushed_at else "-" end' 2>/dev/null)
  br=$(printf '%s' "$j" | jq -r 'if type=="object" and (.items|length)>0 then .items[0].default_branch else "-" end' 2>/dev/null)
  rd=""; lang=""
  for r in "$br" main master; do
    [ -z "$r" ] || [ "$r" = "-" ] && continue
    for n in README.md readme.md README.rst README; do
      code=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$r/$n")
      if [ "$code" = "200" ]; then
        body=$(curl -s "https://raw.githubusercontent.com/$slug/$r/$n" | tr '\n' ' ')
        rd="$r/$n"
        lang=$(printf '%s' "$body" | grep -oiE '\bis now archived\b|\bthis (repo|repository|project) is archived\b|\bno longer maintained\b|\bunmaintained\b|\bno longer actively maintained\b|\bdeprecated\b|\bread-only\b|\bread only\b|\bsin mantenimiento\b|\bproject is dead\b|\bnot maintained\b' | sort -u | tr '\n' ';')
        break 2
      fi
    done
  done
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$arch" "$st" "$pu" "$br" "${rd:-NO_README}" "${lang:--}"
  sleep 2
done
