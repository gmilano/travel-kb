#!/usr/bin/env bash
# 164: el renombre importa donde esta la RECOMENDACION, no en el censo.
# Cuenta citas del nombre VIEJO y del NUEVO en los 8 entregables. Cero red.
set -uo pipefail
cd "$(dirname "$0")/../../.." || exit 1
F="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
: > compose/code/p164-renombre/citas164.tsv
while IFS=$'\t' read -r vie nue; do
  [ -z "$vie" ] && continue
  cv=$(grep -oF "$vie" $F 2>/dev/null | wc -l | tr -d ' ')
  cn=$(grep -oF "$nue" $F 2>/dev/null | wc -l | tr -d ' ')
  if [ "$cv" -gt 0 ] && [ "$cn" -gt 0 ]; then st=AMBOS_CITADOS
  elif [ "$cv" -gt 0 ]; then st=SOLO_VIEJO_CITADO
  elif [ "$cn" -gt 0 ]; then st=SOLO_NUEVO_CITADO
  else st=NINGUNO_CITADO; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$st" "$vie" "$cv" "$nue" "$cn" >> compose/code/p164-renombre/citas164.tsv
done < compose/code/p164-renombre/pares27.tsv
sort -t$'\t' -k3,3nr compose/code/p164-renombre/citas164.tsv -o compose/code/p164-renombre/citas164.tsv
