#!/usr/bin/env bash
# 175-P5 canal 4, SEGUNDA version. La primera uso '// "NADA"' sobre un cuerpo 422
# y jq devolvio el OBJETO DE ERROR entero: 11 pares mal etiquetados (175-D3).
# CONTROL DE FORMA obligatorio: solo un owner/repo cuenta como respuesta.
set -u
canon() {
  local r; r=$(gh api -X GET search/repositories -f q="repo:$1" --jq '.items[0].full_name' 2>/dev/null | head -1)
  if printf '%s' "$r" | grep -qE '^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*$'; then printf '%s' "$r"; else printf 'NO_INDEXADO'; fi
}
printf 'izq\tder\tcanon_izq\tcanon_der\thash_igual\tlectura\n'
while IFS=$'\t' read -r A B HE; do
  ca=$(canon "$A"); sleep 2.1; cb=$(canon "$B"); sleep 2.1
  if [ "$HE" = "no" ]; then l="NO_ES_RENOMBRE(cuerpos distintos)"
  elif [ "$ca" = "NO_INDEXADO" ] && [ "$cb" = "$B" ]; then l="RENOMBRE(izq fuera del indice, der dentro, cuerpo igual)"
  elif [ "$ca" = "$A" ] && [ "$cb" = "$B" ]; then l="DOS_INDEXADOS_CUERPO_IGUAL(fork o espejo, NO renombre)"
  else l="CANAL_CIEGO"; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$A" "$B" "$ca" "$cb" "$HE" "$l"
done
