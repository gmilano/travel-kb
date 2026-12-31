#!/usr/bin/env bash
# pasada 159 — cota 159-P1. Presencia de cada id de ruido en los OCHO entregables,
# con la sonda que la propia pasada 157 dejo escrita.
# NO mide emision: mide REDACCION. El limite se declara (159-D3).
set -u
cd "$(dirname "$0")/../../.." || exit 1
CANON="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
       verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for n in $(seq "${1:-20}" "${2:-260}"); do
  c=0
  for f in $CANON; do grep -qiE "ruido .?#$n([^0-9]|$)" "$f" && c=$((c+1)); done
  [ "$c" -gt 0 ] && printf '#%-4s %d/8\n' "$n" "$c"
done
