#!/usr/bin/env bash
# 170-P3: a freshness claim = same line carries a github slug AND a staleness quantity.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 1
F="agents/top.md repos/foundations.md repos/trending.md verticals/solutions.md intel/trends.md compose/patterns.md agents/trending.md"
for f in $F; do
  grep -nE '[0-9]+ (meses|años) (sin|parad|de abandono)' "$f" | while IFS= read -r l; do
    n=${l%%:*}; body=${l#*:}
    slug=$(printf '%s' "$body" | grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | head -1 | sed 's#github\.com/##')
    [ -z "$slug" ] && continue
    q=$(printf '%s' "$body" | grep -oE '[0-9]+ (meses|años) (sin|parad|de abandono)' | head -1)
    printf '%s\t%s\t%s\t%s\n' "$f" "$n" "$slug" "$q"
  done
done | awk -F'\t' '!seen[$3]++'
