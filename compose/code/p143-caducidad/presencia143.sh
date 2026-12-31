#!/usr/bin/env bash
# `143-P4` / `143-P5` -- el slug que devolvieron las ocho consultas, ¿YA esta en una fila?
# `grep -F` literal sobre los 8 ficheros de contenido.
set -u
cd "$(cd "$(dirname "$0")/../../.." && pwd)"
FICH="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
presente() { grep -F -c "$1" $FICH 2>/dev/null | awk -F: '{s+=$2} END{print s+0}'; }

echo "=== CONTROLES DE PRESENCIA (antes de cualquier veredicto) ==="
for pos in "Qloapps/QloApps" "public-transport/transitous"; do
  echo "POS  $pos -> $(presente "$pos") celdas   (esperado >0)"
done
for neg in "gmilano/no-existe-143-alpha" "fictional-org/repo-inventado-143"; do
  echo "NEG  $neg -> $(presente "$neg") celdas   (esperado 0)"
done
echo
echo "=== CANAL GLOBAL: slugs de github.com devueltos por las 4 consultas globales ==="
printf '%-56s %7s  %s\n' SLUG CELDAS CANAL
nuevos=0
while IFS='|' read -r slug canal; do
  [ -z "$slug" ] && continue
  n=$(presente "$slug")
  printf '%-56s %7s  %s\n' "$slug" "$n" "$canal"
  [ "$n" -eq 0 ] && nuevos=$((nuevos+1))
done <<'TSV'
yealexchen/flyai|global-1 agentes
virajmishra1/wander-agent|global-1 agentes
All-Hands-AI/OpenHands|global-1 agentes (no-travel)
browser-use/browser-use|global-1 agentes (no-travel)
FoundationAgents/MetaGPT|global-1 agentes (no-travel)
Shubhamsaboo/awesome-llm-apps|global-1 agentes (no-travel)
michaelpersonal/trip-optimizer|global-2 trending
Trunks820/Yuntu|global-2 trending
alibaba-flyai/flyai-skill|global-2 trending
pydevcasts/travelai|global-2 trending
aneelv75/github-trending|global-2 trending (no-travel)
imcody/ASP.NET-MVC-Customer-Billing-Management|global-3 verticales
espocrm/espocrm|global-3 verticales
frappe/erpnext|global-3 verticales
apache/ofbiz|global-3 verticales
odoo/odoo|global-3 verticales
TSV
echo
echo "slugs del canal global con 0 celdas (candidatos a NUEVO): $nuevos"
echo
echo "=== CANAL REGIONAL: slugs de github.com devueltos por las 4 consultas regionales ==="
echo "North America : 0 slugs de github.com (Deloitte, Skift, Phocuswright, altexsoft, hospitalitynet)"
echo "EMEA          : 0 slugs de github.com (Skift, Marriott Bonvoy, Mastercard, EU Tourism Platform)"
echo "APAC          : 0 slugs de github.com (Phocuswire, Skift, Expedia Group, Agoda, WiT)"
echo "LATAM         : 0 slugs de github.com (travel2latam, Skift, MarketsandMarkets, altexsoft)"
echo "TOTAL REGIONAL: 0  -> \`143-P4\` ACIERTO si 0 (decimocuarta saturacion)"
