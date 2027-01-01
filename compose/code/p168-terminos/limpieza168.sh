#!/usr/bin/env bash
# 168-P4 - nominacion 4 de la 167 (tendencia 15): medir el REEMPLAZO, no solo la contaminacion.
# 🔴 168-D: LA PRIMERA VERSION DE ESTE INSTRUMENTO ERA CIRCULAR. El termino consultado estaba
# DENTRO del vocabulario de dominio, asi que "Gran Turismo" casaba `turismo` y se contaba EN
# DOMINIO por construccion: los dos controles envenenados de la 167 salieron 0,0 % y 3,0 %.
# ARREGLO: el termino consultado se RETIRA del vocabulario antes de clasificar sus propios
# resultados. Un clasificador no puede usar como evidencia la palabra por la que se pregunto.
# Guardia de TRES ESTADOS heredado de 168-P5.
DOM_BASE='hotel|hotelaria|hosteler|flight|vuelo|voo|aviao|avion|airline|aerolinea|aerea|aerien|travel|viaje|viagem|voyage|trip|itinerar|itinerari|booking|reserva|reservation|tourism|turismo|tour|hostel|airport|aeropuerto|aeroport|gds|amadeus|sabre|pms|passenger|pasajero|passageiro|hospitality|ski|cruise|crucero|cruzeiro|rail|train|tren|trem|transport|destin|roteiro|passagem|billet|pasaje'
for termo in "$@"; do
  # --- retirar del vocabulario toda alternativa emparentada con el termino consultado
  dom=""
  for alt in $(echo "$DOM_BASE" | tr '|' ' '); do
    skip=""
    for w in $termo; do
      lw=$(echo "$w" | tr 'A-Z' 'a-z' | sed 's/[^a-z]//g')
      [ -z "$lw" ] && continue
      case "$lw" in *"$alt"*) skip=1;; esac
      case "$alt" in *"$lw"*) skip=1;; esac
    done
    [ -z "$skip" ] && dom="$dom|$alt"
  done
  dom="${dom#|}"
  out=$(gh api -X GET search/repositories -f q="$termo in:name,description" -f per_page=100 2>&1); rc=$?
  if [ $rc -ne 0 ]; then
    if echo "$out" | grep -qE 'HTTP 422|Validation Failed'; then echo -e "$termo\tESTADO_422\t-\t-\t-\t-"; continue; fi
    echo -e "$termo\tESTADO_DESCONOCIDO_ABORTA\t-\t-\t-\t-"; continue
  fi
  tc=$(echo "$out" | jq -r 'if type=="object" and has("total_count") then .total_count else "NOFORMA" end')
  if [ "$tc" = "NOFORMA" ] || [ -z "$tc" ]; then echo -e "$termo\tESTADO_DESCONOCIDO_ABORTA\t-\t-\t-\t-"; continue; fi
  if [ "$tc" = "0" ]; then echo -e "$termo\tESTADO_CERO_BIEN_FORMADO\t0\t0\t-\t-"; continue; fi
  n=$(echo "$out" | jq -r '(.items//[])|length')
  echo "$out" | jq -r '(.items//[])[]|((.name//"")+" "+(.description//""))' > /tmp/res168.$$
  dentro=$(grep -icE "$dom" /tmp/res168.$$)
  fuera=$((n - dentro))
  pct=$(awk -v f="$fuera" -v n="$n" 'BEGIN{if(n==0)print "-"; else printf "%.1f", 100*f/n}')
  top=$(grep -ivE "$dom" /tmp/res168.$$ | tr 'A-Z' 'a-z' | grep -oE '[a-z]{4,}' \
        | sort | uniq -c | sort -rn | head -3 | awk '{print $2"("$1")"}' | tr '\n' ' ')
  rm -f /tmp/res168.$$
  echo -e "$termo\tESTADO_FILA\t$n\t$fuera\t${pct}%\t$top"
done
