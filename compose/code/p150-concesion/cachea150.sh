#!/usr/bin/env bash
# Descarga UNA vez el cuerpo de cada slug. Rama y grafia LEIDAS de familias149.tsv (149-D4: no a mano).
# Para los NINGUNA se barren 6 grafias x 2 ramas (incluye las 3 que 149-P5 recupero).
set -uo pipefail
OUT=cuerpos
get() { # slug branch spelling -> 0 si guardo
  local slug="$1" br="$2" sp="$3"
  local dst="$OUT/$(echo "$slug" | tr '/' '__')"
  local c; c=$(curl -s -o "$dst.tmp" -w '%{http_code}' --max-time 25 \
        "https://raw.githubusercontent.com/$slug/$br/$sp")
  if [ "$c" = "200" ] && [ "$(wc -c <"$dst.tmp" | tr -d ' ')" -ge 200 ]; then
    mv "$dst.tmp" "$dst"
    printf '%s\t%s\t%s\t%s\n' "$slug" "$br" "$sp" "$(wc -c <"$dst" | tr -d ' ')"
    return 0
  fi
  rm -f "$dst.tmp"; return 1
}
one() {
  IFS=$'\t' read -r slug br sp _rest <<<"$1"
  if [ "$br" != "-" ]; then get "$slug" "$br" "$sp" && return 0; fi
  for b in main master; do
    for s in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING LICENSE-MIT; do
      get "$slug" "$b" "$s" && return 0
    done
  done
  printf '%s\t-\t-\t0\n' "$slug"
}
export -f get one; export OUT
awk -F'\t' '{print $1"\t"$2"\t"$3}' familias149.tsv | while IFS= read -r l; do printf '%s\n' "$l"; done \
  | xargs -P 8 -d '\n' -n 1 bash -c 'one "$0"' > cache150.tsv
sort -o cache150.tsv cache150.tsv
wc -l < cache150.tsv
