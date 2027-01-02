#!/usr/bin/env bash
# pasada 196 -- 196-P1. Audita las 8 nominaciones de la 195 contra el arbol.
# Para cada nominacion: consulta a compose/INDICE.md y ls de compose/code/p*/.
# NO decide: EMITE CANDIDATOS. La adjudicacion es A MANO (190-P1).
cd "$(git rev-parse --show-toplevel)" || exit 1          # 191-D5
OUT=compose/code/p196-nominaciones/candidatos196.txt
: > "$OUT"
consulta () {   # $1 = id nominacion, $2.. = terminos
  local id="$1"; shift
  { echo "================ NOMINACION $id"
    for t in "$@"; do
      echo "---- termino: «$t»"
      echo "  [INDICE.md]"
      grep -in -- "$t" compose/INDICE.md | sed 's/^/    /' | head -6
      echo "  [instrumentos compose/code/p*/ y compose/*.py]"
      grep -rilF -- "$t" compose/code compose --include='*.py' --include='*.sh' 2>/dev/null | sed 's/^/    /' | head -8
    done
  } >> "$OUT"
}
consulta 1 "nominacion" "audita" "auditar la lista"
consulta 2 "sujeto" "primera celda" "celda vecina" "8 palabras"
consulta 3 "huerfana" "verifica192" "editar la fila"
consulta 4 "nombre vivo" "404_ALMACENADO" "public-transit"
consulta 5 "Elastic License" "Sustainable Use" "Business Source" "Commons Clause" "PolyForm"
consulta 6 "NO RE-NOMINAR" "erp permisivo"
consulta 7 "licencia de gmilano" "LICENSE de la KB"
consulta 8 "rotation.json" "rotacion"
echo "FIN 8 nominaciones consultadas" >> "$OUT"
