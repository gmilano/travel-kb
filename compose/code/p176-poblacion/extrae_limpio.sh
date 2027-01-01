#!/usr/bin/env bash
# pasada 176 -- 176-P2. Misma regla de pertenencia SELLADA en la 175 (un slug entra
# solo si aparece dentro de una URL github.com/<owner>/<repo>), MAS la exclusion de
# las lineas dentro de bloques cercados ```.
# Modo: $1 = "limpio" (excluye bloques) | "crudo" (175, incluye todo)
set -u
cd "$(dirname "$0")/../../.." || exit 1
MODO="${1:-limpio}"
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
RESERVADOS='^(orgs|topics|features|search|about|pricing|settings|notifications|explore|sponsors|collections|marketplace|apps|login|join|new|codespaces|users|site|readme|security|customer-stories|enterprise|trending)$'

for f in $FICHEROS; do
  if [ "$MODO" = "limpio" ]; then
    # awk: alterna dentro/fuera en cada linea que EMPIEZA por ``` (tras espacios)
    awk '/^[[:space:]]*```/ {dentro = !dentro; next} !dentro' "$f"
  else
    cat "$f"
  fi
done \
 | grep -ohE 'github\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*' \
 | sed -E 's#^github\.com/##' \
 | sed -E 's/[.,;:)\]}>"'"'"'*`]+$//' \
 | awk -F/ 'NF==2 && $1!="" && $2!=""' \
 | awk -F/ -v res="$RESERVADOS" '$1 !~ res' \
 | sed -E 's/\.git$//' \
 | sort -u
