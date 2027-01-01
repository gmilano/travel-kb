#!/usr/bin/env bash
# 170-P2 follow-up: is the live recovery channel the MANIFEST rather than more grant-file spellings?
# The KB already recovered Y-66/Traveler (pyproject.toml), amith-vp/indian-railway-mcp (package.json)
# and contextsprite/plugin-transitous (Cargo.toml) that way.
set -u
M="package.json pyproject.toml Cargo.toml composer.json setup.py pubspec.yaml"
printf 'slug\tmanifiesto\trama\tcampo_license\n'
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  found=""
  for r in main master; do for m in $M; do
    body=$(curl -s "https://raw.githubusercontent.com/$slug/$r/$m" 2>/dev/null)
    code=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$r/$m" 2>/dev/null)
    [ "$code" != "200" ] && continue
    lic=$(printf '%s' "$body" | tr '\n' ' ' | grep -oiE '"license"[[:space:]]*:[[:space:]]*"[^"]{1,40}"|license[[:space:]]*=[[:space:]]*\{?[[:space:]]*(text[[:space:]]*=[[:space:]]*)?"[^"]{1,40}"' | head -1)
    if [ -n "$lic" ]; then printf '%s\t%s\t%s\t%s\n' "$slug" "$m" "$r" "$lic"; found=1; break 2; fi
  done; done
  [ -z "$found" ] && printf '%s\t-\t-\tNINGUNO\n' "$slug"
done
