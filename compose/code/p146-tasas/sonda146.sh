#!/usr/bin/env bash
# Pasada 146 - `146-P2`. Los 26 slugs de la clase SIN MEDIR de la 145.
# Nominacion 6 de la 145 APLICADA: la rama por defecto se resuelve con `git ls-remote --symref`
# ANTES de barrer grafias (`145-D8`: workspaces-frontend vivia en `develop`, navitia en `dev`).
# `Patron 305`: NUNCA `curl -sI` detras de este proxy; se pide %{http_code}.
set -u
OUT=/home/user/travel-kb/compose/code/p146-tasas
mkdir -p "$OUT/blobs"
: > "$OUT/sonda146.tsv"

SLUGS="stayingapi/airbnb-api melodyne/laf-server caiyunapp/mcp-caiyun-weather
ano-kuhanathan/eurostat-mcp cyanheads/eurostat-mcp-server Aryan-Jhaveri/mcp-statcan
cyanheads/oecd-mcp-server cyanheads/imf-mcp-server markchweya/sdmx-data-mcp
gmb-eudi/go-eudi-rpcert hove-io/navitia camunda/camunda OFA-Sys/Chinese-CLIP
cquest/aixmParser KDE/itinerary MobilityData/gbfs-json-schema google/transit
opentraveldata/opentraveldata ClickHouse/adsb.exposed
kat-djc/aphis-inspection-citations-flags nabeelio/phpvms openscope/openscope
darkrei08/cron-alloggiati-web lob3l/DatiAlloggiatiWeb apache/ofbiz krayin/laravel-crm"

# 20 grafias: leccion de retail 89-D9 (LICENCE britanica, COPYING) y de los barridos de 15/26/41/45
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.md
COPYING.txt LICENSE.rst license license.md LICENSE-MIT LICENSE-APACHE MIT-LICENSE
MIT-LICENSE.txt UNLICENSE NOTICE COPYRIGHT LICENSE-2.0.txt"

for slug in $SLUGS; do
  # --- 1. rama por defecto REAL + existencia, en UNA llamada ---
  symref=$(timeout 40 git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null \
            | awk '/^ref:/{print $2}' | head -1)
  if [ -z "$symref" ]; then
    printf '%s\tNO_EXISTE_O_SIN_ACCESO\t-\t-\t-\n' "$slug" >> "$OUT/sonda146.tsv"
    echo "  $slug : ls-remote vacio" >&2
    continue
  fi
  rama=${symref#refs/heads/}
  encontrado=0
  for g in $GRAFIAS; do
    url="https://raw.githubusercontent.com/$slug/$rama/$g"
    code=$(timeout 25 curl -s -o "$OUT/blobs/tmp.body" -w '%{http_code}' "$url" 2>/dev/null)
    if [ "$code" = "200" ]; then
      bytes=$(wc -c < "$OUT/blobs/tmp.body")
      safe=$(echo "$slug" | tr '/' '__')
      mv "$OUT/blobs/tmp.body" "$OUT/blobs/${safe}__${g}"
      printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$g" "200" "$bytes" >> "$OUT/sonda146.tsv"
      encontrado=$((encontrado+1))
    fi
  done
  if [ "$encontrado" = "0" ]; then
    printf '%s\t%s\tSIN_CONCESION_EN_20_GRAFIAS\t-\t-\n' "$slug" "$rama" >> "$OUT/sonda146.tsv"
  fi
  echo "  $slug @ $rama : $encontrado grafias" >&2
done
rm -f "$OUT/blobs/tmp.body"
echo "SONDA146_TERMINADA" >> "$OUT/sonda146.tsv"   # centinela: `139-D5`, vacio != terminado
