#!/usr/bin/env bash
set -u
OUT=remedido173.tsv
echo -e "slug\testado\tstars\tpushed_at\tmeses\tlic_api" > "$OUT"
while read -r s; do
  j=$(gh api -X GET search/repositories -f q="repo:$s" 2>/dev/null)
  tc=$(echo "$j" | jq -r '.total_count // "ERR"' 2>/dev/null || echo ERR)
  if [ "$tc" = "ERR" ] || [ -z "$tc" ] || [ "$tc" = "null" ]; then
    echo -e "$s\tAPI_ERROR\t-\t-\t-\t-" >> "$OUT"; sleep 2.5; continue
  fi
  if [ "$tc" = "0" ]; then
    echo -e "$s\tNO_INDEXADO\t-\t-\t-\t-" >> "$OUT"; sleep 2.5; continue
  fi
  st=$(echo "$j" | jq -r '.items[0].stargazers_count'); pu=$(echo "$j" | jq -r '.items[0].pushed_at'); li=$(echo "$j" | jq -r '.items[0].license.spdx_id // "-"')
  m=$(python3 -c "
import datetime
try:
    d=datetime.datetime.strptime('$pu','%Y-%m-%dT%H:%M:%SZ'); print(round((datetime.datetime(2027,1,1)-d).days/30.44,1))
except Exception: print('-')")
  echo -e "$s\tOK\t$st\t$pu\t$m\t$li" >> "$OUT"
  sleep 2.5
done < muestra_run.txt
echo "SWEEP_DONE"
