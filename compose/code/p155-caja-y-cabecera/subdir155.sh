#!/usr/bin/env bash
# 155-P4 -- LA CONCESION EN SUBDIRECTORIO (`Patron 361`: OpenCPN concede en data/license.txt y
# ningun barrido de RAIZ lo ve). 19 ausencias x 6 directorios x 4 grafias = 456 sondas.
set -uo pipefail
cd "$(dirname "$0")"
AUS=../p154-dos-canales/ausencias19.tsv
DIRS=(data doc docs legal licenses res)
GRAF=(LICENSE LICENSE.md LICENSE.txt COPYING)
: > subdir155.tsv
while IFS=$'\t' read -r slug rama; do
  [ -n "${slug:-}" ] || continue
  for d in "${DIRS[@]}"; do
    for g in "${GRAF[@]}"; do
      url="https://raw.githubusercontent.com/$slug/$rama/$d/$g"
      dest="cuerpos155/$(echo "$slug" | tr '/' '_')__${rama}__${d}_${g}"
      code=$(curl -s -o "$dest" -w '%{http_code}' --max-time 20 "$url")
      if [ "$code" = "200" ]; then
        printf '%s\t%s\t%s/%s\t200\t%s B\n' "$slug" "$rama" "$d" "$g" "$(wc -c < "$dest")" >> subdir155.tsv
      else
        rm -f "$dest"
        printf '%s\t%s\t%s/%s\t%s\t-\n' "$slug" "$rama" "$d" "$g" "$code" >> subdir155.tsv
      fi
    done
  done
done < "$AUS"
echo "--- sondas: $(wc -l < subdir155.tsv) ---"
