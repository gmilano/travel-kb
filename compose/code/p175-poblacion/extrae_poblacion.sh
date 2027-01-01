#!/usr/bin/env bash
# pasada 175 -- 175-P1. Regla de pertenencia SELLADA: un slug entra en la poblacion
# solo si aparece dentro de una URL github.com/<owner>/<repo>.
# NO endurece el regex de la 174: cambia la FUENTE. Cero red.
set -u
cd "$(dirname "$0")/../../.." || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

# Rutas de github.com que NO son owner/repo
RESERVADOS='^(orgs|topics|features|search|about|pricing|settings|notifications|explore|sponsors|collections|marketplace|apps|login|join|new|codespaces|users|site|readme|security|customer-stories|enterprise|trending)$'

for f in $FICHEROS; do
  grep -ohE 'github\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*' "$f" 2>/dev/null
done \
 | sed -E 's#^github\.com/##' \
 | sed -E 's/[.,;:)\]}>"'"'"'*`]+$//' \
 | awk -F/ 'NF==2 && $1!="" && $2!=""' \
 | awk -F/ -v res="$RESERVADOS" '$1 !~ res' \
 | sed -E 's/\.git$//' \
 | sort -u
