#!/bin/bash
# pasada 193 -- 193-P3: .archived es campo de PRIMERA PARTE en search/repositories.
# 191-D5: arrancar en la raiz.  191-D4: </dev/null en el bucle.  191-D3: pgrep antes.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p193-archivados
if [ "$(pgrep -cf 'barre193.sh')" -gt 2 ]; then echo "YA CORRIENDO -- abortado (191-D3)"; exit 1; fi

# poblacion declarada: los 1.169 slugs de repos/foundations.md, subconjunto de 300 determinista
grep -ohE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' repos/foundations.md \
  | sed 's|.*github.com/||' | sed 's/[.)]*$//' | sort -u > "$OUT/censo1169.txt"
head -300 "$OUT/censo1169.txt" > "$OUT/poblacion300.txt"
echo "censo=$(wc -l < "$OUT/censo1169.txt") poblacion=$(wc -l < "$OUT/poblacion300.txt")"

: > "$OUT/archived193.tsv"
# CONTROLES EN LA MISMA CORRIDA (189-D1): positivo + negativo, antes de los datos
for ctl in ropensci-archive/citesdb valhalla/valhalla; do
  a=$(gh api -X GET search/repositories -f q="repo:$ctl" --jq '.items[0].archived' 2>/dev/null </dev/null)
  echo -e "CTL\t$ctl\t$a" >> "$OUT/archived193.tsv"
  sleep 2.2
done

n=0
while read -r slug; do
  n=$((n+1))
  j=$(gh api -X GET search/repositories -f q="repo:$slug" 2>/dev/null </dev/null)
  # 188-D4 / 89-D8: comprobar la FORMA antes de contar. total_count ausente => error, no dato.
  tc=$(printf '%s' "$j" | jq -r '.total_count // "ERR"' 2>/dev/null)
  if [ "$tc" = "ERR" ]; then
    echo -e "ERR\t$slug\t-\t-\t-" >> "$OUT/archived193.tsv"
  elif [ "$tc" = "0" ]; then
    echo -e "AUSENTE\t$slug\t-\t-\t-" >> "$OUT/archived193.tsv"
  else
    printf '%s' "$j" | jq -r --arg s "$slug" '.items[0] | "DATO\t\($s)\t\(.archived)\t\(.pushed_at)\t\(.license.spdx_id // "-")"' >> "$OUT/archived193.tsv"
  fi
  [ $((n % 50)) -eq 0 ] && echo "... $n / 300"
  sleep 2.2
done < "$OUT/poblacion300.txt"
echo "FIN n=$n"
