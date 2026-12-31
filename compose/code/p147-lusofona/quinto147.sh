#!/usr/bin/env bash
# 147-P3: el QUINTO canal (Patron 316) sobre la poblacion de AUSENCIA.
# Grafias SELLADAS, 9 por repo. Patron 305: %{http_code}, nunca `curl -sI`.
GRAFIAS=(REUSE.toml .reuse/dep5 LICENSES/MIT.txt LICENSES/Apache-2.0.txt
         LICENSES/BSD-3-Clause.txt LICENSES/GPL-3.0-or-later.txt
         LICENSES/AGPL-3.0-or-later.txt LICENSES/CC0-1.0.txt LICENSES/CC-BY-4.0.txt)
while IFS=$'\t' read -r slug rama; do
  [ -z "$slug" ] && continue
  hits=""
  for g in "${GRAFIAS[@]}"; do
    code=$(curl -s -o /dev/null -w '%{http_code}' \
      "https://raw.githubusercontent.com/$slug/$rama/$g")
    [ "$code" = "200" ] && hits="$hits $g"
  done
  if [ -n "$hits" ]; then printf '%s\t%s\tHIT\t%s\n' "$slug" "$rama" "${hits# }"
  else printf '%s\t%s\t-\t-\n' "$slug" "$rama"; fi
done
echo "QUINTO147_TERMINADO"
