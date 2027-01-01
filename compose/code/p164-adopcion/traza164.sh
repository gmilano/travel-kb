#!/usr/bin/env bash
# 164-P4 — una cifra de adopcion es TRAZABLE si en su propio parrafo lleva (a) un MEDIDOR nombrado
# y (b) una POBLACION (quien / cuantos / que se pregunto). Las ambiguas se IMPRIMEN para auditoria.
set -uo pipefail
cd "$(dirname "$0")/../../.." || exit 1
start=$(grep -nE '^## Oportunidades por región — pasada 155' intel/market.md | head -1 | cut -d: -f1)
awk -v s="$start" 'NR>=s' intel/market.md > /tmp/m155.txt
# parrafos: separados por linea en blanco
awk 'BEGIN{RS="";FS="\n"} /[0-9]{1,3} ?%/ {gsub(/\n/," ");print}' /tmp/m155.txt > /tmp/paras.txt
tot=0; ok=0; bad=0
: > compose/code/p164-adopcion/sin_traza164.txt
while IFS= read -r p; do
  case "$p" in *adopci*|*Adopci*|*"usan"*|*"usando"*|*"planific"*) : ;; *) continue;; esac
  tot=$((tot+1))
  medidor=no; poblacion=no
  printf '%s' "$p" | grep -qiE 'Booking\.com|Expedia|Marriott|Agoda|Skift|Phocuswright|Phocuswire|Amadeus|Simon-Kucher|Deloitte|TransPerfect|Euromonitor|MarketsandMarkets|Dentsu|Sabre|encuesta|survey|informe|report' && medidor=si
  printf '%s' "$p" | grep -qiE 'sobre (más de )?[0-9.]+|[0-9.]+ (encuestados|viajeros|profesionales|empresas|ejecutivos)|de (los )?viajeros|de (los )?negocios|de las empresas|de (los )?ejecutivos|franja|18–24|55–64' && poblacion=si
  if [ "$medidor" = si ] && [ "$poblacion" = si ]; then ok=$((ok+1));
  else bad=$((bad+1)); printf 'MEDIDOR=%s POBLACION=%s :: %s\n\n' "$medidor" "$poblacion" "$(printf '%s' "$p" | cut -c1-220)" >> compose/code/p164-adopcion/sin_traza164.txt; fi
done < /tmp/paras.txt
printf 'parrafos de adopcion con cifra desde la 155 = %s\n  TRAZABLES (medidor+poblacion) = %s\n  SIN TRAZA COMPLETA          = %s  (cota sellada: >= 4)\n' "$tot" "$ok" "$bad"
