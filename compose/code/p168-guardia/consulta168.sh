#!/usr/bin/env bash
# 168-P5 - nominacion 6 de la 167 (167-G1): search/repositories tiene TRES estados y todo
# instrumento de esta KB los ha confundido al menos una vez.
#   422            -> no indexado / renombrado, Y TUMBA EL LOTE ENTERO (167-P2)
#   total_count:0  -> respuesta BIEN FORMADA: git resuelve, el indice no tiene fila
#   fila           -> hay datos
# 89-D8 de retail: un objeto de error no esta vacio ni es "null", asi que un bucle sin
# guardia cuenta sus propios errores como exitos. Aqui se ABORTA ante un cuarto estado.
q_one() {
  local slug="$1" out rc
  out=$(gh api -X GET search/repositories -f q="repo:$slug" 2>&1); rc=$?
  if [ $rc -ne 0 ]; then
    if echo "$out" | grep -qE 'HTTP 422|Validation Failed|422'; then
      echo -e "$slug\tESTADO_422\t-\t-\t-\t-"; return 0
    fi
    echo -e "$slug\tESTADO_DESCONOCIDO_ABORTA\t-\t-\t-\t$(echo "$out" | head -1 | cut -c1-80)"; return 2
  fi
  # guardia de FORMA: total_count debe existir y ser un numero
  local tc; tc=$(echo "$out" | jq -r 'if type=="object" and has("total_count") then .total_count else "NOFORMA" end' 2>/dev/null)
  case "$tc" in
    ''|NOFORMA|null) echo -e "$slug\tESTADO_DESCONOCIDO_ABORTA\t-\t-\t-\tsin total_count"; return 2;;
    0) echo -e "$slug\tESTADO_CERO_BIEN_FORMADO\t-\t-\t-\t-"; return 0;;
  esac
  echo "$out" | jq -r --arg s "$slug" '.items[0] | [$s,"ESTADO_FILA",(.full_name//"-"),(.stargazers_count|tostring),(.pushed_at//"-"),((.archived|tostring)+"/"+(.license.spdx_id//"null"))] | @tsv'
}
for s in "$@"; do q_one "$s" || echo "ABORTADO EN $s" >&2; done
