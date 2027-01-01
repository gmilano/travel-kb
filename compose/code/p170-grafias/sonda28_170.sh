#!/usr/bin/env bash
# 170-P2: re-probe "sin concesion" with 28 SPELLINGS x 2 BRANCHES (56 probes/slug).
# 169-D5: 19 of 49 grants live on `master` -> probing only `main` loses 38.8%.
# Lowercase spellings included: itskovacs/trip kept its MIT in `license.txt`.
set -u
G="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt license license.md license.txt \
licence licence.md licence.txt COPYING COPYING.txt COPYING.md copying NOTICE NOTICE.txt NOTICE.md \
LICENSE-MIT LICENSE-APACHE LICENSE.rst license.rst MIT-LICENSE MIT-LICENSE.txt UNLICENSE COPYRIGHT LICENSING.md"
printf 'slug\tencontrado\trama\tgrafia\tbytes\n'
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  hit=""
  for r in main master; do
    for g in $G; do
      out=$(curl -s -w '\n%{http_code}' "https://raw.githubusercontent.com/$slug/$r/$g" 2>/dev/null)
      code=$(printf '%s' "$out" | tail -1)
      if [ "$code" = "200" ]; then
        body=$(printf '%s' "$out" | sed '$d')
        printf '%s\tSI\t%s\t%s\t%s\n' "$slug" "$r" "$g" "$(printf '%s' "$body" | wc -c)"
        mkdir -p cuerpos && printf '%s' "$body" > "cuerpos/$(printf '%s' "$slug" | sed 's#/#__#')__${r}__${g}"
        hit=1; break 2
      fi
    done
  done
  [ -z "$hit" ] && printf '%s\tNO\t-\t-\t0\n' "$slug"
done
