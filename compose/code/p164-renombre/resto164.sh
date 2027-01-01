#!/usr/bin/env bash
set -u
: > resto164.tsv
while read -r slug; do
  [ -z "$slug" ] && continue
  if timeout 45 git ls-remote "https://github.com/$slug" HEAD >/tmp/r.$$ 2>/dev/null; then
    h=$(awk '{print $1; exit}' /tmp/r.$$)
  else h=""; fi
  rm -f /tmp/r.$$
  if [ -z "$h" ]; then printf '%s\tAUSENTE_DE_VERDAD\t-\t-\n' "$slug" >> resto164.tsv; continue; fi
  r=$(timeout 60 gh api -X GET search/commits -f q="hash:$h" -f per_page=10 \
      --jq '[.total_count,([.items[].repository.full_name]|unique|join(","))]|@tsv' 2>/dev/null)
  tc=$(printf '%s' "$r" | cut -f1); repos=$(printf '%s' "$r" | cut -f2)
  dest=$(printf '%s' "$repos" | tr ',' '\n' | grep -viE "^${slug}$" | paste -sd, -)
  if [ -n "$dest" ]; then printf '%s\tRENOMBRE_PROBADO\t%s\t%s\n' "$slug" "$dest" "$h" >> resto164.tsv
  elif [ "${tc:-0}" = 0 ]; then printf '%s\tVIVO_SHA_NO_INDEXADO\t-\t%s\n' "$slug" "$h" >> resto164.tsv
  else printf '%s\tVIVO_MISMO_NOMBRE\t%s\t%s\n' "$slug" "$repos" "$h" >> resto164.tsv; fi
  sleep 2
done < resto28.txt
