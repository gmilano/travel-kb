#!/usr/bin/env bash
# pasada 175 -- 175-P3, SEGUNDA version. La primera uso solo la grafia
# "serie de ruido #N" y habria publicado 142 huecos falsos. La 158 ya dejo escrito
# que hay TRES grafias con TRES maximos. Esta barre todas.
set -u
cd "$(dirname "$0")/../../.." || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for f in $FICHEROS; do
  grep -inE '(serie de )?ruido[^0-9#]{0,8}#[0-9]+' "$f" 2>/dev/null | while IFS=: read -r ln rest; do
    echo "$rest" | grep -oiE '(serie de )?ruido[^0-9#]{0,8}#[0-9]+' | grep -oE '[0-9]+$' | while read -r id; do
      printf '%s\t%s\t%s\n' "$id" "$f" "$ln"
    done
    # rangos: #A-#B  /  #A–#B  -> cuenta tambien el extremo B
    echo "$rest" | grep -oE '#[0-9]+[–-]#?[0-9]+' | while read -r r; do
      b=$(echo "$r" | grep -oE '[0-9]+$'); printf '%s\t%s\t%s\n' "$b" "$f" "$ln"
    done
  done
done | sort -n -k1,1 -u
