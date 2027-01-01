#!/usr/bin/env bash
# 171-P3: the MANIFEST channel.  A manifest field is a DECLARATION, not a grant text.
set -u
probe() {
  slug="$1"
  for r in main master; do
    for m in package.json composer.json; do
      v=$(curl -s -m 15 "https://raw.githubusercontent.com/$slug/$r/$m" 2>/dev/null \
          | tr -d '\n' | grep -oE '"license"[[:space:]]*:[[:space:]]*"[^"]*"' | head -1 \
          | sed 's/.*:[[:space:]]*"//; s/"$//')
      [ -n "$v" ] && { printf '%s\t%s\t%s\t%s\n' "$slug" "$r" "$m" "$v"; return; }
    done
    for m in pyproject.toml Cargo.toml; do
      v=$(curl -s -m 15 "https://raw.githubusercontent.com/$slug/$r/$m" 2>/dev/null \
          | grep -iE '^[[:space:]]*license[[:space:]]*=' | head -1 \
          | sed 's/.*=[[:space:]]*//; s/^[{"'"'"']*//; s/["'"'"'}]*$//; s/text[[:space:]]*=[[:space:]]*//')
      [ -n "$v" ] && { printf '%s\t%s\t%s\t%s\n' "$slug" "$r" "$m" "$v"; return; }
    done
  done
  printf '%s\t-\tSIN_MANIFIESTO\t-\n' "$slug"
}
export -f probe
xargs -P 12 -I{} bash -c 'probe "$@"' _ {} < poblacion_p3.txt
