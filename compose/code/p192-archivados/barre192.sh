#!/bin/bash
# pasada 192 -- 192-P5 (nominacion 4): sucesor con owner de ARCHIVO sobre los 361 slugs
# en filas de verticals/solutions.md. 4 grafias. 191-D4: </dev/null en todo comando de red.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p192-archivados
: > "$OUT/hits192.tsv"
probe(){
  h=$(timeout 25 git ls-remote "https://github.com/$1" HEAD 2>/dev/null </dev/null | awk '{print substr($1,1,12)}')
  [ -n "$h" ] && printf '%s\t%s\n' "$1" "$h" >> "$OUT/hits192.tsv"
}
export -f probe; export OUT
# controles ANTES de contar (188-D4 / 189-D1): positivo conocido y negativo
{ echo "== CONTROLES =="
  echo -n "  ctrl+ ropensci-archive/citesdb -> "; timeout 25 git ls-remote https://github.com/ropensci-archive/citesdb HEAD 2>/dev/null </dev/null | awk '{print substr($1,1,12)}'
  echo -n "  ctrl- zzz-nope-zzz/zzz-archive -> '"; timeout 25 git ls-remote https://github.com/zzz-nope-zzz/zzz-archive HEAD 2>/dev/null </dev/null | awk '{print substr($1,1,12)}' | tr -d '\n'; echo "'"
} 1>&2
xargs -a "$OUT/sondas192.txt" -P 12 -I{} bash -c 'probe "$@"' _ {}
echo "FIN: $(wc -l < "$OUT/hits192.tsv") sondas con HEAD" 1>&2
