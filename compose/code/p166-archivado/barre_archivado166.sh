#!/usr/bin/env bash
# 166-P2 — barrido de `archived` sobre la poblacion de slugs de FILA DE TABLA de los tres
# ficheros de catalogo. Canal: search/repositories con `user:` OR-eado (medido en la 166:
# 3 owners en 1 consulta devuelven 33 repos). `gh api repos/{slug}` es 403 en esta sesion
# (17.a pasada de este limite en la flota), por eso no se usa.
#
# Salida: TSV  full_name  archived  stars  pushed_at  spdx
# Limite de busqueda: 30/min -> se duerme entre lotes.
set -u
POB="${1:?uso: $0 <fichero-de-slugs> <salida.tsv>}"
OUT="${2:?}"
LOTE="${LOTE:-10}"
: > "$OUT"
# owners distintos, preservando el caso tal como se cito
cut -d/ -f1 "$POB" | sort -u > "$OUT.owners"
TOT=$(wc -l < "$OUT.owners")
echo "owners=$TOT lote=$LOTE consultas~$(( (TOT+LOTE-1)/LOTE ))" >&2
n=0
while read -r -a BATCH; do
  Q=""
  for o in "${BATCH[@]}"; do Q="$Q user:$o"; done
  # paginar hasta 10 paginas (1000, el tope duro de la API de busqueda)
  for p in 1 2 3 4 5 6 7 8 9 10; do
    RES=$(gh api -X GET search/repositories -f q="$Q" -f per_page=100 -f page="$p" \
          --jq '.items[] | [.full_name, (.archived|tostring), (.stargazers_count|tostring), .pushed_at, (.license.spdx_id // "null")] | @tsv' 2>/dev/null)
    [ -z "$RES" ] && break
    printf '%s\n' "$RES" >> "$OUT"
    [ "$(printf '%s\n' "$RES" | wc -l)" -lt 100 ] && break
  done
  n=$((n+LOTE))
  echo "  ...$n/$TOT owners" >&2
  sleep 2.2
done < <(xargs -n "$LOTE" < "$OUT.owners")
echo "filas crudas: $(wc -l < "$OUT")" >&2
