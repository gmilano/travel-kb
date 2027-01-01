#!/usr/bin/env bash
# p173: re-medir pushed_at de los slugs de agents/top.md.
# COLUMNA DE ESTADO OBLIGATORIA: un error de API NO vota (leccion tendencia 44).
set -u
SRC="$1"; OUT="$2"
grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' "$SRC" \
  | sed 's#github\.com/##' | sed 's#\.git$##' \
  | grep -vE '^(features|topics|about|sponsors|orgs|settings|apps)/' \
  | sort -u > "${OUT%.tsv}_slugs.txt"
echo -e "slug\testado\tstars\tpushed_at\tmeses\tlic_api" > "$OUT"
while read -r s; do
  j=$(gh api -X GET search/repositories -f q="repo:$s" 2>/dev/null)
  tc=$(echo "$j" | jq -r '.total_count // "ERR"' 2>/dev/null || echo ERR)
  if [ "$tc" = "ERR" ] || [ -z "$tc" ]; then
    echo -e "$s\tAPI_ERROR\t-\t-\t-\t-" >> "$OUT"; continue
  fi
  if [ "$tc" = "0" ]; then
    echo -e "$s\tNO_INDEXADO\t-\t-\t-\t-" >> "$OUT"; continue
  fi
  st=$(echo "$j" | jq -r '.items[0].stargazers_count')
  pu=$(echo "$j" | jq -r '.items[0].pushed_at')
  li=$(echo "$j" | jq -r '.items[0].license.spdx_id // "-"')
  m=$(python3 -c "
import datetime,sys
try:
    d=datetime.datetime.strptime('$pu','%Y-%m-%dT%H:%M:%SZ')
    print(round((datetime.datetime(2027,1,1)-d).days/30.44,1))
except Exception: print('-')
")
  echo -e "$s\tOK\t$st\t$pu\t$m\t$li" >> "$OUT"
  sleep 2.5
done < "${OUT%.tsv}_slugs.txt"
