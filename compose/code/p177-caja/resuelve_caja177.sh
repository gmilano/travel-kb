#!/usr/bin/env bash
# pasada 177 -- 177-P2. Nombre canonico de las 6 colisiones de caja.
# 🔴 DEFECTO DE LA NOMINACION, registrado: `ls-remote` NO devuelve un nombre, devuelve REFS.
# Prueba existencia, no caja. El nombre canonico lo da `full_name` de search/repositories.
# Se usan LOS DOS canales y se dice cual contesta que pregunta.
set -u
cd "$(dirname "$0")" || exit 1
OUT=caja177.tsv
printf 'slug_lower\texiste_lsremote\tfull_name_api\tstars\tlicencia_api\tarchivado\n' > "$OUT"
while read -r lc; do
  [ -z "$lc" ] && continue
  if git ls-remote "https://github.com/$lc" HEAD >/dev/null 2>&1; then ex=SI; else ex=NO; fi
  j=$(gh api -X GET search/repositories -f q="repo:$lc" --jq '.items[0] | [.full_name, (.stargazers_count|tostring), (.license.spdx_id // "null"), (.archived|tostring)] | @tsv' 2>/dev/null)
  [ -z "$j" ] && j=$'ERROR\t-\t-\t-'
  printf '%s\t%s\t%s\n' "$lc" "$ex" "$j" >> "$OUT"
  sleep 2
done < colisiones_lower.txt
cat "$OUT"
