#!/bin/bash
# pasada 191 -- 191-P4: de los 81 grupos de OWNERS REALMENTE DISTINTOS, cuantos son
# pares predecesor/sucesor por IDENTIDAD DE HEAD. Patron 475: HEAD igual no distingue
# alias de fork-sin-divergir; se publica la IDENTIDAD, no la causa.
# Patron 488: el control positivo se VERIFICA antes de usarlo.
cd "$(git rev-parse --show-toplevel)" || exit 1
IN=compose/code/p191-vocabulario/homo191_owners.tsv
OUT=compose/code/p191-homonimos/pares191.tsv
h(){ timeout 30 git ls-remote "https://github.com/$1" HEAD 2>/dev/null | awk '{print substr($1,1,12)}'; }
{ echo "== CONTROLES (189-D1) =="
  echo "  ctrl+ Qloapps/QloApps      -> $(h Qloapps/QloApps)"
  echo "  ctrl+ webkul/hotelcommerce -> $(h webkul/hotelcommerce)   (la KB afirma MISMO HEAD)"
  echo "  ctrl- zzz-nope-zzz/zzz     -> '$(h zzz-nope-zzz/zzz)'     (debe ser vacio)"
} 1>&2
printf 'grupo\tslugs\theads\tidentidad\n' > $OUT
while IFS=$'\t' read -r grupo slugs; do
  [ -z "$grupo" ] && continue
  hs=""; ok=1
  IFS=';' read -ra arr <<< "$slugs"
  for s in "${arr[@]}"; do
    x=$(h "$s"); [ -z "$x" ] && x="SIN"; hs+="$x;"
  done
  hs=${hs%;}
  # identidad: >=2 slugs del grupo comparten HEAD no vacio
  id=$(python3 -I -c "
import sys,collections
hs='''$hs'''.split(';')
c=collections.Counter(x for x in hs if x not in ('SIN',''))
dup=[k for k,v in c.items() if v>1]
print('MISMO-HEAD' if dup else ('SIN-DATO' if not c else 'DISTINTO'))")
  printf '%s\t%s\t%s\t%s\n' "$grupo" "$slugs" "$hs" "$id" >> $OUT
done < "$IN"
echo "FIN: $(( $(wc -l < $OUT) - 1 )) grupos"
