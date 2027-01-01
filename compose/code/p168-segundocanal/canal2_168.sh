#!/usr/bin/env bash
# 168-P2 - nominacion 2 de la 167 (167-D4): el codigo HTTP de github.com es 403 CONSTANTE y
# no separa nada. Para escribir "no existe" hacen falta DOS canales y solo habia uno (ls-remote).
# Canal A: raw.githubusercontent sobre 4 ramas x 4 ficheros tipicos -> un 200 PRUEBA existencia.
# Canal B: search/repositories por NOMBRE con el owner SUELTO -> busca el repo renombrado/movido.
# Ninguno de los dos es ls-remote ni el HTML de github.com.
RAMAS=(main master develop trunk)
FICHEROS=(README.md readme.md LICENSE package.json requirements.txt .gitignore)
for slug in "$@"; do
  owner="${slug%%/*}"; name="${slug##*/}"
  # --- Canal A: raw
  a="NO_ENCONTRADO"; via="-"
  for r in "${RAMAS[@]}"; do for f in "${FICHEROS[@]}"; do
    code=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$r/$f")
    if [ "$code" = "200" ]; then a="EXISTE"; via="$r/$f"; break 2; fi
  done; done
  # --- Canal B: search por nombre, owner suelto
  b=$(gh api -X GET search/repositories -f q="$name in:name" -f per_page=100 2>/dev/null \
      | jq -r --arg n "$name" --arg o "$owner" \
        'if type=="object" and has("total_count") then
           (.items // []) | map(select((.name|ascii_downcase)==($n|ascii_downcase)))
           | if length==0 then "B_SIN_COINCIDENCIA_DE_NOMBRE"
             else ( map(.full_name) | join(",") ) end
         else "B_SIN_FORMA" end' 2>/dev/null)
  [ -z "$b" ] && b="B_SIN_FORMA"
  echo -e "$slug\tA_raw=$a\t$via\tB=$b"
done
