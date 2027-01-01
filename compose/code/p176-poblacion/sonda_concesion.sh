#!/usr/bin/env bash
# pasada 176 -- 176-P6. Sonda de CONCESION por lectura de fichero, no por badge ni por
# el campo `license` de la API (asercion de tercero). 15 grafias x 2 ramas.
# curl -sI es 403 en este entorno (17.a pasada): se usa -o /dev/null -w '%{http_code}'.
set -u
SLUG="$1"; shift
RAMAS="${*:-main master}"
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENSE-MIT LICENSE-APACHE
COPYING COPYING.md COPYRIGHT NOTICE license license.md License LICENSE.rst"
for r in $RAMAS; do
  for g in $GRAFIAS; do
    u="https://raw.githubusercontent.com/$SLUG/$r/$g"
    c=$(curl -s -o /dev/null -w '%{http_code}' "$u")
    [ "$c" = "200" ] && echo "200  $r/$g  ->  $u"
  done
done
echo "--- fin sonda de $SLUG ---"
