#!/usr/bin/env bash
# p161-censo — barrido de `archived` + `pushed_at` + estrellas sobre el catálogo de travel.
# Agrupa 8 qualifiers `repo:` por consulta a `gh api search/repositories`.
#
# ⚠️ GUARDA DELIBERADA (`161-D3`): una respuesta VACÍA de la API no es ausencia del
# repositorio. Sin esta guarda, un 403/429 de rate-limit marca los 8 slugs del lote como
# "no resueltos" y el barrido publica repos vivos como inexistentes. Se reintenta con
# espera larga y, si aun así falla, el lote va a .apierror y NO a .missing.
#
# Uso: censo.sh <fichero-de-slugs> <n-slugs|0=todos> <fichero-salida.tsv>
# Salida TSV: slug  archived  stars  pushed_at  spdx  default_branch
set -uo pipefail
SLUGS="$1"; N="${2:-0}"; OUT="$3"
if [ "$N" -gt 0 ]; then head -n "$N" "$SLUGS" > "$OUT.in"; else cp "$SLUGS" "$OUT.in"; fi
: > "$OUT"; : > "$OUT.missing"; : > "$OUT.apierror"
total=$(wc -l < "$OUT.in"); q=0; errs=0
while mapfile -t -n 8 batch && [ ${#batch[@]} -gt 0 ]; do
  qs=""; for s in "${batch[@]}"; do qs="$qs repo:$s"; done
  ok=0
  for attempt in 1 2 3; do
    resp=$(gh api -X GET search/repositories -f q="${qs# }" -f per_page=100 2>/dev/null)
    # una respuesta válida SIEMPRE trae total_count, aunque sea 0
    if [ -n "$resp" ] && printf '%s' "$resp" | jq -e 'has("total_count")' >/dev/null 2>&1; then ok=1; break; fi
    sleep $((attempt * 20))
  done
  if [ "$ok" = "1" ]; then
    printf '%s' "$resp" | jq -r '.items[]? | [.full_name,(.archived|tostring),(.stargazers_count|tostring),.pushed_at,(.license.spdx_id // "null"),.default_branch] | @tsv' >> "$OUT"
    for s in "${batch[@]}"; do
      grep -qiE "^$(printf '%s' "$s" | sed 's/[.[\*^$]/\\&/g')"$'\t' "$OUT" || echo "$s" >> "$OUT.missing"
    done
  else
    errs=$((errs+1)); for s in "${batch[@]}"; do echo "$s" >> "$OUT.apierror"; done
  fi
  q=$((q+1))
  [ $((q % 25)) -eq 0 ] && printf '  ...%d consultas, %d resueltos, %d lotes en error\n' "$q" "$(wc -l < "$OUT")" "$errs" >&2
  sleep 2
done < "$OUT.in"
printf 'CONSULTAS=%d PEDIDOS=%d RESUELTOS=%d NO_RESUELTOS=%d LOTES_EN_ERROR=%d SLUGS_EN_ERROR=%d\n' \
  "$q" "$total" "$(wc -l < "$OUT")" "$(wc -l < "$OUT.missing")" "$errs" "$(wc -l < "$OUT.apierror")"
