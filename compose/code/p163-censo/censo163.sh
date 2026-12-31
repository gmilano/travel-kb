#!/usr/bin/env bash
# p163-censo — RE-CENSO del catálogo con `fork:true` (nominación 1 de la 162 / `Patrón 394`).
#
# Diferencias con `censo.sh` de la 161, que es lo que esta pasada mide:
#   1. `fork:true` en TODAS las consultas. Sin él, `search/repositories` EXCLUYE LOS FORKS y
#      un fork archivado es invisible al censo. Control del sobre, pasado antes de correr:
#      un lote de 8 que contiene un fork conocido devuelve 7 sin `fork:true` y 8 con él.
#   2. `sleep 2.5` en vez de `sleep 2`. El techo medido de `search` es 30/min
#      (`gh api rate_limit` -> .resources.search.limit). A 2 s se apunta a 30/min EXACTOS,
#      es decir justo en el borde; a 2,5 s se apunta a 24/min.
#   3. Se conserva la guarda de `161-D3`: una respuesta sin `total_count` es ERROR, no
#      ausencia, y el lote va a .apierror y NO a .missing.
#
# Uso: censo163.sh <fichero-de-slugs> <fichero-salida.tsv>
# Salida TSV: slug  fork  archived  stars  pushed_at  spdx  default_branch
set -uo pipefail
SLUGS="$1"; OUT="$2"
cp "$SLUGS" "$OUT.in"
: > "$OUT"; : > "$OUT.missing"; : > "$OUT.apierror"
total=$(wc -l < "$OUT.in"); q=0; errs=0
while mapfile -t -n 8 batch && [ ${#batch[@]} -gt 0 ]; do
  qs=""; for s in "${batch[@]}"; do qs="$qs repo:$s"; done
  ok=0
  for intento in 1 2 3; do
    resp=$(gh api -X GET search/repositories -f q="${qs# } fork:true" -f per_page=100 2>/dev/null)
    if [ -n "$resp" ] && printf '%s' "$resp" | jq -e 'has("total_count")' >/dev/null 2>&1; then ok=1; break; fi
    sleep $((intento * 20))
  done
  if [ "$ok" = "1" ]; then
    printf '%s' "$resp" | jq -r '.items[]? | [.full_name,(.fork|tostring),(.archived|tostring),(.stargazers_count|tostring),.pushed_at,(.license.spdx_id // "null"),.default_branch] | @tsv' >> "$OUT"
    for s in "${batch[@]}"; do
      grep -qiE "^$(printf '%s' "$s" | sed 's/[.[\*^$]/\\&/g')"$'\t' "$OUT" || echo "$s" >> "$OUT.missing"
    done
  else
    errs=$((errs+1)); for s in "${batch[@]}"; do echo "$s" >> "$OUT.apierror"; done
  fi
  q=$((q+1))
  [ $((q % 25)) -eq 0 ] && printf '  ...%d consultas, %d resueltos, %d lotes en error\n' "$q" "$(wc -l < "$OUT")" "$errs" >&2
  sleep 2.5
done < "$OUT.in"
printf 'CONSULTAS=%d PEDIDOS=%d RESUELTOS=%d NO_RESUELTOS=%d LOTES_EN_ERROR=%d SLUGS_EN_ERROR=%d\n' \
  "$q" "$total" "$(wc -l < "$OUT")" "$(wc -l < "$OUT.missing")" "$errs" "$(wc -l < "$OUT.apierror")"
