#!/usr/bin/env bash
set -u
printf 'slug\trama\tlengua_de_archivo\tsujeto_es_el_proyecto\n'
while IFS=$'\t' read -r slug enc rama grafia bytes; do
  [ "$enc" != "SI" ] && continue
  hit=""
  for r in "$rama" main master; do
    for n in README.md readme.md README.rst; do
      c=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$r/$n")
      if [ "$c" = "200" ]; then
        b=$(curl -s "https://raw.githubusercontent.com/$slug/$r/$n" | tr '\n' ' ')
        l=$(printf '%s' "$b" | grep -oiE '\bis now archived\b|\bno longer maintained\b|\bunmaintained\b|\bnot maintained\b|\bproject is dead\b|\bwork in progress\b|\bWIP\b' | sort -u | tr '\n' ';')
        printf '%s\t%s\t%s\t%s\n' "$slug" "$r/$n" "${l:--}" "$([ -z "$l" ] && echo limpio || echo REVISAR)"
        hit=1; break 2
      fi
    done
  done
  [ -z "$hit" ] && printf '%s\t-\tNO_README\t-\n' "$slug"
done < p6_concesion.tsv
