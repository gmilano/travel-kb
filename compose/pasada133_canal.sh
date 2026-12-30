#!/usr/bin/env bash
# pasada 133 — canal de API. GLOBAL vs REGIONAL, con CONTROL POSITIVO obligatorio.
# 🔴 `132-D2`: `+` como separador se envia literal y devuelve VACIO, que es
# indistinguible de un canal agotado. Aqui se usan ESPACIOS, siempre.
# 🔴 `132-D2` tambien obliga: no se declara saturacion sin una consulta hermana
# que SI devuelva filas, en la MISMA corrida y con la MISMA sintaxis.
set -uo pipefail
q() {
  echo "### [$1] $2"
  gh api -X GET search/repositories \
     -f q="$2" -f sort=stars -f order=desc -f per_page=8 \
     --jq '.total_count as $t | "  total_count=\($t)", (.items[]? | "  \(.full_name)\t\(.stargazers_count)★\t\(.license.spdx_id // "sin-campo")\t\(.pushed_at[0:10])")' \
     2>&1 | head -12
  echo
}
echo "========== CONTROL POSITIVO (debe devolver filas) =========="
q CONTROL+ "language:python stars:>50000"
echo "========== CONTROL NEGATIVO (debe devolver 0) =========="
q CONTROL- "zzqqxx-no-such-term-133 in:name"
echo "========== CANAL GLOBAL =========="
q GLOBAL "travel agent AI in:name,description stars:>20 pushed:>2026-09-01"
q GLOBAL "itinerary planner LLM in:name,description stars:>10 pushed:>2026-09-01"
q GLOBAL "hotel booking agent MCP in:name,description pushed:>2026-06-01"
q GLOBAL "flight search agent in:name,description stars:>10 pushed:>2026-06-01"
echo "========== CANAL REGIONAL (133-P7, decimonovena) =========="
q REGIONAL "travel AI North America in:name,description"
q REGIONAL "travel AI EMEA in:name,description"
q REGIONAL "travel AI APAC in:name,description"
q REGIONAL "travel AI LATAM in:name,description"
