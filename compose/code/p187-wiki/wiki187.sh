#!/bin/bash
# pasada 187 -- 187-P5: el canal WIKI, que esta KB no ha barrido nunca.
# Paso 1: de los slugs del censo, quedarse con los que NO tienen fichero de concesion.
# Paso 2: barrer el wiki de esos, en 4 grafias (`89-D9`: una grafia no es el canal).
CENSO=/home/user/travel-kb/compose/code/p171-descubre/censo_total.txt
N=${1:-200}
GRAFIAS_LIC="LICENSE LICENSE.md LICENCE LICENSE.txt COPYING license"
GRAFIAS_WIKI="Home.md Home.mediawiki Home.rst Home.textile"
printf 'slug\tlic_hallada\twiki_hallado\tgrafia_wiki\tdeclara_licencia\n' > wiki187.tsv
sin=0; con=0
tail -n +400 "$CENSO" | head -n "$N" | while read -r s; do
  [ -z "$s" ] && continue
  lic=""
  for g in $GRAFIAS_LIC; do
    c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 12 "https://raw.githubusercontent.com/$s/HEAD/$g")
    [ "$c" = "200" ] && { lic="$g"; break; }
  done
  if [ -n "$lic" ]; then continue; fi          # tiene concesion: no es del universo
  wg=""; decl=""
  for g in $GRAFIAS_WIKI; do
    body=$(curl -s --max-time 12 -w '\n%{http_code}' "https://raw.githubusercontent.com/wiki/$s/$g")
    code=$(printf '%s' "$body" | tail -1)
    if [ "$code" = "200" ]; then
      wg="$g"
      txt=$(printf '%s' "$body" | head -n -1)
      d=$(printf '%s' "$txt" | grep -oiE '(MIT|Apache[- ]2\.0|BSD[- ]?[0-9]?[- ]?Clause|AGPL[- ]?3|LGPL[- ]?[23]|GPL[- ]?[23]|MPL[- ]?2\.0|ISC|Unlicense|CC0|CC[- ]BY|EUPL|OSL[- ]?3\.0|proprietary|propietari)' | head -1)
      [ -n "$d" ] && decl="$d"
      break
    fi
  done
  printf '%s\t%s\t%s\t%s\t%s\n' "$s" "NO(6 grafias)" "${wg:-NO}" "${wg:-}" "${decl:-}" >> wiki187.tsv
done
echo "FIN"
