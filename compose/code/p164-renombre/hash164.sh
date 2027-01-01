#!/usr/bin/env bash
# CANAL GENERAL DE RENOMBRE: search/commits q=hash:<HEAD> -> repositorio canonico.
# Ve cambios de NOMBRE y de DUENO a la vez. Una consulta por slug.
# Control positivo: google/transit HEAD 68a4380e -> MobilityData/gtfs (total_count 1).
# Control negativo: sha inventado -> 0.
set -u
: > hash164.tsv
while IFS=$'\t' read -r slug head; do
  [ -z "$slug" ] && continue
  res=$(timeout 60 gh api -X GET search/commits -f q="hash:$head" -f per_page=20 \
        --jq '[.total_count, ([.items[].repository.full_name]|unique|join(","))]|@tsv' 2>/dev/null)
  [ -z "$res" ] && res=$(printf 'APIERR\tAPIERR')
  tc=$(printf '%s' "$res" | cut -f1); repos=$(printf '%s' "$res" | cut -f2)
  # el propio slug no cuenta como destino
  dest=$(printf '%s' "$repos" | tr ',' '\n' | grep -viE "^${slug}$" | paste -sd, -)
  if [ -n "$dest" ]; then verd=RENOMBRE_PROBADO; else
     if [ "$tc" = 0 ]; then verd=SHA_NO_INDEXADO; else verd=MISMO_NOMBRE; fi
  fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$verd" "${dest:--}" "$head" "$tc" >> hash164.tsv
  sleep 2
done < nocanon9.tsv
column -t -s$'\t' hash164.tsv
