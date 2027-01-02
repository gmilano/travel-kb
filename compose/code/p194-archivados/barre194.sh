#!/bin/bash
# pasada 194 -- 194-P4 (nominacion 3 de la 193): completar .archived sobre los 869 restantes.
# 191-D5: arrancar en la raiz.  191-D4: </dev/null en el bucle.  191-D3: pgrep antes.
# 193-D7: OUT NUEVO y propio de la 194 -- NO se escribe en p193-archivados.
# 193-D8: el log cierra con FIN; no consumir la salida sin FIN.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p194-archivados
if [ "$(pgrep -cf 'barre194.sh')" -gt 2 ]; then echo "YA CORRIENDO -- abortado (191-D3)"; exit 1; fi

# Censo re-derivado HOY (no se reutiliza el de la 193): misma expresion, para que sea comparable.
grep -ohE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' repos/foundations.md \
  | sed 's|.*github.com/||' | sed 's/[.)]*$//' | sort -u > "$OUT/censo194.txt"
# Los 300 de la 193 eran head -300 del mismo censo ordenado: el resto es tail -n +301
tail -n +301 "$OUT/censo194.txt" > "$OUT/resto869.txt"
echo "censo=$(wc -l < "$OUT/censo194.txt") resto=$(wc -l < "$OUT/resto869.txt")"

: > "$OUT/archived194.tsv"
# CONTROLES EN LA MISMA CORRIDA (189-D1), antes de los datos. Positivo verificado (Patron 488).
for ctl in ropensci-archive/citesdb valhalla/valhalla; do
  a=$(gh api -X GET search/repositories -f q="repo:$ctl" --jq '.items[0].archived' 2>/dev/null </dev/null)
  echo -e "CTL\t$ctl\t$a" >> "$OUT/archived194.tsv"
  sleep 2.2
done

n=0
while read -r slug; do
  n=$((n+1))
  j=$(gh api -X GET search/repositories -f q="repo:$slug" 2>/dev/null </dev/null)
  tc=$(printf '%s' "$j" | jq -r '.total_count // "ERR"' 2>/dev/null)
  if [ "$tc" = "ERR" ]; then
    echo -e "ERR\t$slug\t-\t-\t-" >> "$OUT/archived194.tsv"
  elif [ "$tc" = "0" ]; then
    echo -e "AUSENTE\t$slug\t-\t-\t-" >> "$OUT/archived194.tsv"
  else
    printf '%s' "$j" | jq -r --arg s "$slug" '.items[0] | "DATO\t\($s)\t\(.archived)\t\(.pushed_at)\t\(.license.spdx_id // "-")"' >> "$OUT/archived194.tsv"
  fi
  [ $((n % 100)) -eq 0 ] && echo "... $n / 869"
  sleep 2.2
done < "$OUT/resto869.txt"
echo "FIN n=$n"
