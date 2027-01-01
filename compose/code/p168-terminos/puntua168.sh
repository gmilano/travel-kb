#!/usr/bin/env bash
# 168-P4 paso 2 - CONTAMINACION = cuota de REPOSITORIOS que contienen el HOMONIMO DECLARADO.
# El homonimo se DECLARA tras leer los co-terminos por repo del paso 1; no se adivina.
# 🔴 Dos versiones anteriores de este instrumento fueron ambas erroneas (168-D2):
#   v1 metia el termino consultado en el vocabulario de dominio -> CIRCULAR (turismo = 0,0 %)
#   v2 retiraba el termino del vocabulario -> SOBREESTRICTO (hotelaria = 93,0 % "contaminado")
# La contaminacion de un termino NO es medible sin NOMBRAR el otro dominio.
D="$(dirname "$0")/crudo"
printf "termino\tidioma\tn\thomonimo_declarado\trepos_con_homonimo\tcontaminacion\n"
while IFS='|' read -r termo idioma veneno; do
  [ -z "$termo" ] && continue
  f="$D/$(echo "$termo" | tr ' ' '_').json"
  [ -s "$f" ] || { echo -e "$termo\t$idioma\tSIN_DESCARGA\t-\t-\t-"; continue; }
  n=$(jq -r '(.items//[])|length' "$f")
  if [ "$veneno" = "NINGUNO" ]; then
    echo -e "$termo\t$idioma\t$n\tNINGUNO_HALLADO\t0\t0.0%"
  else
    c=$(jq -r '(.items//[])[]|((.name//"")+" "+(.description//""))' "$f" | grep -icE "$veneno")
    pct=$(awk -v c="$c" -v n="$n" 'BEGIN{printf "%.1f", 100*c/n}')
    echo -e "$termo\t$idioma\t$n\t$veneno\t$c\t${pct}%"
  fi
done <<'TERMS'
turismo|es (control 167)|gran|
voyage|fr (control 167)|voyager|
hotelaria|pt|NINGUNO|
passagens aereas|pt|NINGUNO|
roteiro de viagem|pt|NINGUNO|
agencia de viajes|es|NINGUNO|
pasajes aereos|es|NINGUNO|
reserva de hotel|es|NINGUNO|
compagnie aerienne|fr|NINGUNO|
agence de voyage|fr|voyager|
billet avion|fr|NINGUNO|
reservation hotel|fr|NINGUNO|
TERMS
