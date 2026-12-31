#!/usr/bin/env bash
# p163-nocanon — re-clasifica los 24 `NO_CANON` de la 162 con taxonomía SIN CAJÓN DE SASTRE.
#
# Clases exhaustivas y excluyentes: CANON | FORK | AUSENTE | ERROR_API
# (RENOMBRE_PROBADO lo decide `prueba_renombre.sh` por identidad de HEAD, no este script.)
#
# DIFERENCIA CON `resuelve_invisibles.sh` DE LA 162, que es lo que esta pasada mide:
#   1. `sleep 1` -> ESPACIADO >= 2,5 s. El techo medido de `search` es 30/min
#      (`gh api rate_limit` -> .resources.search.limit = 30). A 1 s se apunta a 60/min.
#   2. Una respuesta sin `items` NO cae directamente a la rama de `ls-remote`: primero se
#      comprueba que la respuesta TIENE `total_count` (es decir, que la API respondió de
#      verdad). Sin esa guarda, un 403 de rate-limit se publica como "el nombre no es
#      canónico", que es una causa DISTINTA y en dirección opuesta.
#      `censo.sh` de la 161 SÍ llevaba esa guarda (`161-D3`); el sondeo de la 162 la perdió.
#   3. ERROR_API se imprime como clase propia y cuenta como fallo, no se esconde.
#
# Uso: reclasifica163.sh <fichero-de-slugs>   (un slug por línea)
set -uo pipefail
while read -r s; do
  [ -z "$s" ] && continue
  resp=""; ok=0
  for intento in 1 2 3; do
    resp=$(gh api -X GET search/repositories -f q="repo:$s fork:true" -f per_page=3 2>/dev/null)
    if [ -n "$resp" ] && printf '%s' "$resp" | jq -e 'has("total_count")' >/dev/null 2>&1; then ok=1; break; fi
    sleep $((intento * 20))
  done
  if [ "$ok" = "0" ]; then printf 'ERROR_API\t%s\t-\t-\t-\t-\t-\n' "$s"; sleep 2.5; continue; fi
  tc=$(printf '%s' "$resp" | jq -r '.total_count')
  if [ "$tc" -gt 0 ]; then
    linea=$(printf '%s' "$resp" | jq -r '.items[0]|[.full_name,(.fork|tostring),(.archived|tostring),(.stargazers_count|tostring),.pushed_at[0:10],(.license.spdx_id//"null")]|@tsv')
    esfork=$(printf '%s' "$linea" | cut -f2)
    devuelto=$(printf '%s' "$linea" | cut -f1)
    # CANON sólo si el nombre devuelto ES el pedido (ignorando mayúsculas); si no, es otro repo
    if [ "$(printf '%s' "$devuelto" | tr 'A-Z' 'a-z')" = "$(printf '%s' "$s" | tr 'A-Z' 'a-z')" ]; then
      [ "$esfork" = "true" ] && cls=FORK || cls=CANON
    else
      cls=OTRO_NOMBRE
    fi
    printf '%s\t%s\t%s\n' "$cls" "$s" "$linea"
  else
    if git ls-remote "https://github.com/$s" HEAD >/dev/null 2>&1; then
      printf 'RESUELVE_SIN_INDICE\t%s\t-\t-\t-\t-\t-\n' "$s"
    else
      printf 'AUSENTE\t%s\t-\t-\t-\t-\t-\n' "$s"
    fi
  fi
  sleep 2.5
done
