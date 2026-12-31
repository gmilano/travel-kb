#!/usr/bin/env bash
# 152-P4 + 152-P6: 15 grafias x 2 ramas (Patron 343) sobre los 10 supervivientes SIN cuerpo,
# MAS el control positivo (odoo/odoo) y el negativo (dingtom336-gif/flyai-plan-japan-travel)
# EN LA MISMA CORRIDA que produce el numero (143-D2: un control que no atraviesa la ruta
# que produce el numero no es un control).
# curl con %{http_code}, NUNCA -sI (Patron 305).
cd "$(dirname "$0")" || exit 1
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt License License.md license license.md LICENSE-MIT MIT-LICENSE Licence NOTICE"
SLUGS="1sdv/TripStar bustimes/bustimes.org gtfs-zone/gtfs-zone-feed-list itsleeds/UK2GTFS jpatokal/openflights Kamra-PMS/kamra-pms open-ndc/ndc-validator OpenTripPlanner/OpenTripPlanner public-transport/transitous yenbuilds/flightfabric-desktop odoo/odoo dingtom336-gif/flyai-plan-japan-travel"
: > sondas152.tsv
for s in $SLUGS; do
  owner="${s%%/*}"; repo="${s#*/}"; hits=0; total=0
  for br in main master; do
    for g in $GRAFIAS; do
      total=$((total+1))
      url="https://raw.githubusercontent.com/$s/$br/$g"
      code=$(curl -s -o "/tmp/cuerpo_$$" -w '%{http_code}' "$url")
      printf '%s\t%s\t%s\t%s\n' "$s" "$br" "$g" "$code" >> sondas152.tsv
      if [ "$code" = "200" ]; then
        hits=$((hits+1))
        sz=$(wc -c < "/tmp/cuerpo_$$")
        dest="cuerpos152/${owner}_${repo}__${br}__${g}"
        cp "/tmp/cuerpo_$$" "$dest"
        echo "  200 $s $br/$g  ${sz}B"
      fi
    done
  done
  echo "$s -> $hits de $total en 200"
done
rm -f "/tmp/cuerpo_$$"
echo FIN
