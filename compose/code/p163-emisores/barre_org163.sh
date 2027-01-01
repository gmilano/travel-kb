#!/usr/bin/env bash
# p163-emisores — barre `archived` sobre la ORGANIZACIÓN ENTERA de cada emisor de inventario
# citado por esta KB (nominación 6 de la 162). `fork:true` incluido: Patrón 394.
# Techo de `search`: 30/min -> sleep 2.5 y paginado de 100.
set -uo pipefail
for org in "$@"; do
  vivos=0; arch=0; lista=""
  for pag in 1 2 3; do
    r=$(gh api -X GET search/repositories -f q="user:$org fork:true" -f per_page=100 -f page=$pag 2>/dev/null)
    printf '%s' "$r" | jq -e 'has("total_count")' >/dev/null 2>&1 || { echo -e "$org\tERROR_API"; break; }
    n=$(printf '%s' "$r" | jq '.items|length'); [ "$n" = "0" ] && break
    while IFS=$'\t' read -r nm ar st pu li; do
      if [ "$ar" = "true" ]; then arch=$((arch+1)); lista="$lista $nm($st*,$pu,$li)"; else vivos=$((vivos+1)); fi
    done < <(printf '%s' "$r" | jq -r '.items[]|[.full_name,(.archived|tostring),(.stargazers_count|tostring),.pushed_at[0:10],(.license.spdx_id//"null")]|@tsv')
    [ "$n" -lt 100 ] && break
    sleep 2.5
  done
  printf '%s\tTOTAL=%s\tVIVOS=%s\tARCHIVADOS=%s\t%s\n' "$org" "$((vivos+arch))" "$vivos" "$arch" "$lista"
  sleep 2.5
done
