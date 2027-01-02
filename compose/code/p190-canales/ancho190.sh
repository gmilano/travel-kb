#!/usr/bin/env bash
# pasada 190 -- re-sondeo ANCHO de los que no dieron nada a 9x3.
# 23 grafias x 4 ramas = 92 sondas. Incluye el arbol LICENSES/ del estandar REUSE,
# que es como publican KDE y los repos con anotacion por fichero -- canal que
# esta KB ya midio en `public-transport/transitous` (Patron 296).
set -u
s="$1"
for g in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.LESSER COPYING.txt \
         LICENSE-MIT LICENSE-APACHE license license.md license.txt Licence License.md \
         LICENSES/BSD-2-Clause.txt LICENSES/MIT.txt LICENSES/Apache-2.0.txt LICENSES/LGPL-2.0-or-later.txt \
         LICENSES/LGPL-2.1-or-later.txt REUSE.toml .reuse/dep5; do
  for r in HEAD main master develop; do
    u="https://raw.githubusercontent.com/$s/$r/$g"
    c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 12 "$u" 2>/dev/null)
    if [ "$c" = "200" ]; then
      body=$(curl -s --max-time 12 "$u" 2>/dev/null)
      printf '%s\t%s\t%s\t%s\t%s\n' "$s" "$g" "$r" "$(printf '%s' "$body" | wc -c)" "$(printf '%s' "$body" | head -c 260 | tr '\n\t' '  ' | sed 's/  */ /g')"
      exit 0
    fi
  done
done
printf '%s\t-\t-\t0\tNADA-EN-92-SONDAS\n' "$s"
