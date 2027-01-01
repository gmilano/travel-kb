#!/usr/bin/env bash
# pasada 176 -- 176-P2, version CORREGIDA. La nominacion 4 culpaba a los bloques
# cercados ```; medido: de los 3 marcadores solo `acme/repo` estaba en uno.
# `owner/repo` vive en CODIGO EN LINEA (`...`) dentro de PROSA -- y la prosa en
# cuestion es la KB CITANDO SU PROPIA REGLA de pertenencia.
# Esta version excluye bloques cercados Y tramos de codigo en linea.
set -u
cd "$(dirname "$0")/../../.." || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
RESERVADOS='^(orgs|topics|features|search|about|pricing|settings|notifications|explore|sponsors|collections|marketplace|apps|login|join|new|codespaces|users|site|readme|security|customer-stories|enterprise|trending)$'
for f in $FICHEROS; do
  awk '/^[[:space:]]*```/ {dentro = !dentro; next} !dentro' "$f" \
    | sed -E 's/`[^`]*`//g'          # borra los tramos de codigo en linea
done \
 | grep -ohE 'github\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*' \
 | sed -E 's#^github\.com/##' \
 | sed -E 's/[.,;:)\]}>"'"'"'*`]+$//' \
 | awk -F/ 'NF==2 && $1!="" && $2!=""' \
 | awk -F/ -v res="$RESERVADOS" '$1 !~ res' \
 | sed -E 's/\.git$//' \
 | sort -u
