#!/bin/bash
# pasada 187 -- 187-P3: la firma de renombrado sobre >= 300 slugs del censo.
# Firma sellada: raw = 200 Y search/repositories con repo:<slug> = HTTP 422 o total_count 0.
CENSO=/home/user/travel-kb/compose/code/p171-descubre/censo_total.txt
N=${1:-300}
OUT=firma187.tsv
printf 'slug\traw\tsearch\thead\n' > $OUT
head -n "$N" "$CENSO" | while read -r s; do
  [ -z "$s" ] && continue
  r=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "https://raw.githubusercontent.com/$s/HEAD/README.md")
  t=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.total_count' 2>/dev/null)
  if [ -z "$t" ]; then t=422; fi
  h=""
  if [ "$r" = "200" ] && { [ "$t" = "422" ] || [ "$t" = "0" ]; }; then
    h=$(timeout 25 git ls-remote "https://github.com/$s" HEAD 2>/dev/null | awk '{print substr($1,1,12)}')
    [ -z "$h" ] && h="SIN-HEAD"
  fi
  printf '%s\t%s\t%s\t%s\n' "$s" "$r" "$t" "$h" >> $OUT
done
echo "FIN: $(( $(wc -l < $OUT) - 1 )) slugs barridos"
