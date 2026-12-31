#!/usr/bin/env bash
# p163-nocanon — RECUPERA EL NOMBRE CANÓNICO de un slug que `repo:` no ve, y lo PRUEBA por HEAD.
#
# La 162 escribió para 24 slugs: "resuelve por redirección; el nombre canónico NO es legible
# con los canales de este entorno". Esta pasada mide que SÍ lo es: `repo:owner/name` es el
# canal equivocado para un repositorio renombrado (devuelve 422 "the listed users and
# repositories cannot be searched"), y `name in:name` es el correcto.
#
# Cadena de evidencia, en este orden y sin saltarse ninguno:
#   1. ls-remote al nombre VIEJO  -> HEAD_viejo   (si falla: AUSENTE, y se acabó)
#   2. repo:viejo                 -> si hay items y el nombre coincide: CANON (no renombrado)
#   3. <name> in:name             -> candidatos ordenados por estrellas
#   4. ls-remote a cada candidato -> MISMO HEAD byte a byte => RENOMBRE_PROBADO
#      Sin el paso 4 esto sería parecido de nombre, que es lo que `Patrón 395` prohíbe.
#
# 163-D1 (impreso por un control): un `repo:` sobre un repositorio INEXISTENTE y uno sobre
# `facebook/prophet` devuelven el MISMO 422 de 316 bytes. El 422 NO discrimina ausencia de
# renombre; sólo `ls-remote` lo hace. Clasificar por el 422 es clasificar por el instrumento.
#
# Uso: canoniza163.sh <fichero-de-slugs>
set -uo pipefail
api(){ gh api -X GET search/repositories -f q="$1" -f per_page=8 2>/dev/null; }
while read -r viejo; do
  [ -z "$viejo" ] && continue
  nombre="${viejo##*/}"
  ha=$(git ls-remote "https://github.com/$viejo" HEAD 2>/dev/null | awk '{print $1}')
  if [ -z "$ha" ]; then printf 'AUSENTE\t%s\t-\t-\t-\t-\t-\n' "$viejo"; continue; fi
  r=$(api "repo:$viejo fork:true")
  if printf '%s' "$r" | jq -e 'has("total_count") and .total_count>0' >/dev/null 2>&1; then
    printf 'CANON\t%s\t%s\n' "$viejo" "$(printf '%s' "$r" | jq -r '.items[0]|[.full_name,(.fork|tostring),(.archived|tostring),(.stargazers_count|tostring),.pushed_at[0:10],(.license.spdx_id//"null")]|@tsv')"
    sleep 2.5; continue
  fi
  sleep 2.5
  c=$(api "$nombre in:name fork:true")
  if ! printf '%s' "$c" | jq -e 'has("total_count")' >/dev/null 2>&1; then
    printf 'ERROR_API\t%s\t-\t-\t-\t-\t-\n' "$viejo"; sleep 2.5; continue
  fi
  hallado=""
  while IFS=$'\t' read -r cand fk ar st pu li; do
    [ -z "$cand" ] && continue
    [ "$cand" = "$viejo" ] && continue
    hb=$(git ls-remote "https://github.com/$cand" HEAD 2>/dev/null | awk '{print $1}')
    if [ -n "$hb" ] && [ "$hb" = "$ha" ]; then
      printf 'RENOMBRE_PROBADO\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$viejo" "$cand" "$fk" "$ar" "$st" "$pu" "$li" "$ha"
      hallado=1; break
    fi
  done < <(printf '%s' "$c" | jq -r '.items[]|[.full_name,(.fork|tostring),(.archived|tostring),(.stargazers_count|tostring),.pushed_at[0:10],(.license.spdx_id//"null")]|@tsv' | sort -t$'\t' -k4 -nr)
  [ -z "$hallado" ] && printf 'VIVO_SIN_CANDIDATO\t%s\tHEAD=%s\t-\t-\t-\t-\n' "$viejo" "$ha"
  sleep 2.5
done
