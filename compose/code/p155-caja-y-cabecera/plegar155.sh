#!/usr/bin/env bash
# 155-P1 -- pliega las 5 parejas de CAJA a la grafia CANONICA, leida del campo `full_name`
# de `search/repositories` (ver caja155.tsv). Toca SOLO la forma URL `https://github.com/...`,
# que es la que el censo cuenta; NO toca las menciones en prosa/backticks, porque la tabla de la
# pasada 154 que DOCUMENTA las 5 parejas esta escrita asi y borrarla destruiria la prueba del
# propio hallazgo (es la forma de 152: no se corrige una celda borrando la fila que la explica).
set -euo pipefail
cd "$(dirname "$0")/../../.."
F=(agents/top.md agents/trending.md repos/foundations.md repos/trending.md
   verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md)
pliega() { # $1 = grafia NO canonica, $2 = canonica
  for f in "${F[@]}"; do
    sed -i "s#github\.com/$1#github.com/$2#g" "$f"
  done
}
pliega "letsfg/LetsFG"                        "LetsFG/LetsFG"
pliega "qloapps/QloApps"                      "Qloapps/QloApps"
pliega "OpenTripPlanner/OpenTripPlanner"      "opentripplanner/OpenTripPlanner"
pliega "virajmishra1/wander-agent"            "VirajMishra1/wander-agent"
pliega "OpenTravel/OpenTravel-Specifications" "OpenTravel/opentravel-specifications"
