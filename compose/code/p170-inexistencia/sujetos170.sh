#!/usr/bin/env bash
# p170-P1: a candidate is the SUBJECT of a non-existence verdict, not merely co-located with one.
# Two admitted shapes:
#   (a) table row whose FIRST cell is the slug and whose row carries the verdict
#   (b) prose where the slug is immediately followed by the verdict
set -u
cd "$(git rev-parse --show-toplevel)" || exit 1
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
V='NO_EXISTE|No existe con ese slug|no existe con ese slug|ESTADO_422|ESTADO_CERO_BIEN_FORMADO'
echo -e "fichero\tlinea\tslug\tforma\tveredicto"
for f in $FILES; do
  grep -nE "$V" "$f" | while IFS= read -r l; do
    n=${l%%:*}; body=${l#*:}
    # shape (a): first table cell
    s=$(printf '%s' "$body" | sed -n 's/^[[:space:]]*|[[:space:]]*`\?\**\[\?`\?\([A-Za-z0-9_.-]\{1,\}\/[A-Za-z0-9_.-]\{1,\}\)`\?.*/\1/p')
    forma=a
    if [ -z "$s" ]; then
      # shape (b): last slug appearing BEFORE the verdict token on the line
      pre=$(printf '%s' "$body" | sed -E "s/($V).*//")
      s=$(printf '%s' "$pre" | grep -oE '`[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`' | tail -1 | tr -d '`')
      forma=b
    fi
    [ -z "$s" ] && continue
    vd=$(printf '%s' "$body" | grep -oE "$V" | head -1)
    printf '%s\t%s\t%s\t%s\t%s\n' "$f" "$n" "$s" "$forma" "$vd"
  done
done
