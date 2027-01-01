#!/usr/bin/env bash
# 166 - lee la CONCESION del fichero, no la insignia. 18 grafias x 2 ramas.
# `curl -sI` es 403 en este entorno (17.a pasada): se usa -o /dev/null -w '%{http_code}'.
# La leccion de `89-D9` / `152`: cuatro grafias NO son evidencia de ausencia. Aqui van
# `LICENCE` (britanica), `COPYING`, y `license.txt` en minuscula CON extension.
set -u
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.md
         license license.md license.txt licence licence.txt LICENSE-MIT LICENSE-APACHE
         NOTICE NOTICE.md UNLICENSE"
while read -r slug; do
  [ -z "$slug" ] && continue
  found=""
  for rama in main master; do
    for g in $GRAFIAS; do
      url="https://raw.githubusercontent.com/$slug/$rama/$g"
      code=$(curl -s -o /tmp/lic.$$ -w '%{http_code}' --max-time 20 "$url" 2>/dev/null)
      if [ "$code" = "200" ]; then
        b=$(wc -c < /tmp/lic.$$)
        fam=$(head -c 3000 /tmp/lic.$$ | tr 'A-Z' 'a-z' | grep -oiE \
             'mit license|apache license|bsd [0-9]|gnu affero|gnu lesser|gnu general|mozilla public|the unlicense|polyform|elastic license|all rights reserved' \
             | head -1)
        printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama/$g" "$b" "${fam:-SIN_FAMILIA}" "OK"
        found=1; break
      fi
    done
    [ -n "$found" ] && break
  done
  [ -z "$found" ] && printf '%s\t-\t0\tNINGUNA_EN_36_SONDAS\tAUSENTE\n' "$slug"
  rm -f /tmp/lic.$$
done
