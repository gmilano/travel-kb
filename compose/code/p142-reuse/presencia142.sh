#!/usr/bin/env bash
# `142-P4` / `142-P5` — ¿el slug que devolvieron las ocho consultas YA esta en una fila de esta KB?
# Medido con `grep -F` (literal) sobre los 8 ficheros de contenido.
set -u
cd "$(cd "$(dirname "$0")/../../.." && pwd)"
FICH="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

presente() { grep -F -c "$1" $FICH 2>/dev/null | awk -F: '{s+=$2} END{print s+0}'; }

echo "=== CONTROLES DE PRESENCIA (impresos ANTES de cualquier veredicto) ==="
for pos in "Qloapps/QloApps" "public-transport/transitous"; do
  echo "POS  $pos -> $(presente "$pos") celdas   (esperado >0)"
done
for neg in "gmilano/no-existe-142-alpha" "fictional-org/repo-inventado-142"; do
  echo "NEG  $neg -> $(presente "$neg") celdas   (esperado 0)"
done
echo

echo "=== SLUGS DEVUELTOS POR LAS OCHO CONSULTAS DEL PROMPT ==="
printf '%-52s %8s  %s\n' SLUG CELDAS CANAL
while IFS=$'\t' read -r slug canal; do
  [ -z "$slug" ] && continue
  printf '%-52s %8s  %s\n' "$slug" "$(presente "$slug")" "$canal"
done <<'TSV'
yealexchen/flyai	global-1
virajmishra1/wander-agent	global-1
All-Hands-AI/OpenHands	global-1
browser-use/browser-use	global-1
FoundationAgents/MetaGPT	global-1
michaelpersonal/trip-optimizer	global-2
Trunks820/Yuntu	global-2
mater1996/travel-planning	global-2
JourniOne-ai/JourniOne-Planning-Skills	global-2
pydevcasts/travelai	global-2
aneelv75/github-trending	global-2
frappe/erpnext	global-3
imcody/ASP.NET-MVC-Customer-Billing-Management	global-3
TSV
echo
echo "=== CANAL REGIONAL: slugs de repositorio devueltos por las 4 consultas regionales ==="
echo "NINGUNO. Las 4 consultas regionales (North America, EMEA, APAC, LATAM) devolvieron"
echo "prensa sectorial, informes de analista y PDFs de proveedor: CERO slugs de github.com."
