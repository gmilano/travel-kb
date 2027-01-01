#!/usr/bin/env bash
# p170: enumerate non-existence verdicts in the EIGHT content files only.
# Zero network. Reads the clone as-is.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for f in $FILES; do
  grep -nEi 'NO_EXISTE|no existe con ese slug|ESTADO_422|no existe \(404|0 de 12 ficheros|0/12|total_count.{0,6}0' "$f" 2>/dev/null \
  | while IFS= read -r line; do
      printf '%s\t%s\n' "$f" "$(printf '%s' "$line" | cut -c1-240)"
    done
done
