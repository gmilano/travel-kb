#!/usr/bin/env bash
# Canal de renombre que VE los cambios de nombre Y de dueno.
# Nomination 1 de la pasada 163. Punto ciego de la 163: solo miraba el MISMO nombre.
# Canales de candidatos: (a) user:<dueno> fork:true  (b) <nombre> in:name (cualquier dueno)
# Prueba: identidad de HEAD. `git ls-remote` sobre el nombre VIEJO ya sigue la redireccion.
set -u
IN="$1"; OUT="canon164.tsv"; LOG="canon164.log"; : > "$OUT"; : > "$LOG"
while IFS=$'\t' read -r slug head; do
  [ -z "$slug" ] && continue
  owner="${slug%%/*}"; name="${slug##*/}"
  echo "== $slug HEAD=$head" >> "$LOG"
  cands=""
  # (a) mismo dueno, incluidos forks
  a=$(timeout 60 gh api -X GET search/repositories -f q="user:$owner fork:true" -f per_page=100 --jq '.items[]|.full_name' 2>>"$LOG")
  # (b) mismo nombre, cualquier dueno
  b=$(timeout 60 gh api -X GET search/repositories -f q="$name in:name" -f sort=stars -f per_page=50 --jq '.items[]|.full_name' 2>>"$LOG")
  cands=$(printf '%s\n%s\n' "$a" "$b" | grep -v '^$' | grep -viE "^${slug}$" | sort -u)
  n=$(printf '%s\n' "$cands" | grep -c . )
  echo "   candidatos=$n" >> "$LOG"
  hit=""
  for c in $cands; do
    ch=$(timeout 45 git ls-remote "https://github.com/$c" HEAD 2>/dev/null | awk '{print $1; exit}')
    [ -z "$ch" ] && continue
    if [ "$ch" = "$head" ]; then hit="$c"; echo "   HIT $c $ch" >> "$LOG"; break; fi
  done
  if [ -n "$hit" ]; then
    meta=$(timeout 60 gh api -X GET search/repositories -f q="repo:$hit" -f per_page=1 \
      --jq '[.items[0].archived,.items[0].stargazers_count,.items[0].pushed_at,(.items[0].license.spdx_id//"null")]|@tsv' 2>/dev/null)
    printf '%s\tRENOMBRE_PROBADO\t%s\t%s\t%s\t%s\n' "$slug" "$hit" "$head" "$n" "$meta" >> "$OUT"
  else
    printf '%s\tSIGUE_SIN_CANDIDATO\t-\t%s\t%s\t-\n' "$slug" "$head" "$n" >> "$OUT"
  fi
done < "$IN"
cat "$OUT"
