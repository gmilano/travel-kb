#!/usr/bin/env bash
# Paso 1 de la Receta P168-3: bajar 100 resultados por termino.
for t in "$@"; do
  f="res_$(echo "$t" | tr ' ' '_').json"
  gh api -X GET search/repositories -f q="$t" -f per_page=100 -f sort=stars > "$f" 2>&1
  n=$(python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));print(len(d.get("items",[])))' "$f" 2>/dev/null || echo ERR)
  echo -e "$t\t$f\t$n"
done
