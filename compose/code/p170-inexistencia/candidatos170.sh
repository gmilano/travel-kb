#!/usr/bin/env bash
# p170-P1: extract SLUGS that carry a non-existence verdict in the eight content files.
# A candidate = a line with a verdict token AND an owner/repo shaped token.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
grep -nHEi 'NO_EXISTE|NO EXISTE|no existe con ese slug|ESTADO_422|ESTADO_CERO_BIEN_FORMADO|total_count.?:? ?\*{0,2}0|0 de 12' $FILES 2>/dev/null \
| grep -oE '`[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`' \
| tr -d '`' \
| grep -vE '^(gh|api|search|repos|compose|agents|intel|verticals|refs|heads)/' \
| sort -u
