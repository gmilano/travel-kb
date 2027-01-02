#!/bin/bash
# pasada 191 -- adjudicacion de los 24 grupos MISMO-HEAD. Patron 475: HEAD igual NO
# distingue alias de fork-sin-divergir. El discriminador es la FIRMA (Patron 486):
# en un RENOMBRADO, el PREDECESOR sale del indice (search repo: -> 422) y `raw` le
# sigue sirviendo (200). En un FORK sin divergir, AMBOS lados estan indexados.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p191-homonimos/firma_homo191b.tsv
busca(){ local s=$1 out k
  for k in 1 2 3 4 5; do
    out=$(gh api -X GET search/repositories -f q="repo:$s" --jq ".total_count" 2>&1 </dev/null)
    if [[ "$out" =~ ^[0-9]+$ ]]; then echo "$out"; return; fi
    if grep -qE 'HTTP 422' <<<"$out"; then echo 422; return; fi
    if grep -qiE 'rate limit|secondary|abuse|HTTP 403|HTTP 429' <<<"$out"; then sleep 25; continue; fi
    echo ERR; return
  done; echo AGOTADO; }
{ echo "== CONTROLES =="
  echo "  ctrl+ graphhopper/graphhopper -> $(busca graphhopper/graphhopper)"
  echo "  ctrl- zzz-nope-zzz/zzz-nope   -> $(busca zzz-nope-zzz/zzz-nope)"; } 1>&2
printf 'grupo\tslug\traw\tsearch\tveredicto_lado\n' > $OUT
awk -F'\t' 'NR>1 && $4=="MISMO-HEAD"{print $1"\t"$2}' compose/code/p191-homonimos/pares191.tsv | while IFS=$'\t' read -r g slugs; do
  IFS=';' read -ra arr <<< "$slugs"
  for s in "${arr[@]}"; do
    r=$(curl -s -o /dev/null -w "%{http_code}" --max-time 15 "https://raw.githubusercontent.com/$s/HEAD/README.md" </dev/null)
    t=$(busca "$s" </dev/null)
    v=INDEXADO; [ "$t" = "422" ] && v=FUERA-DE-INDICE; [ "$t" = "0" ] && v=CERO
    printf '%s\t%s\t%s\t%s\t%s\n' "$g" "$s" "$r" "$t" "$v" >> $OUT
    sleep 2
  done
done
echo "FIN"
