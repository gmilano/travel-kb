#!/usr/bin/env bash
# 167 - lector de concesion: 16 grafias x 2 ramas, byte-count y familia LEIDA DEL FICHERO.
# Regla comprada por esta KB: una sonda de 4 grafias NO es evidencia de ausencia
# (retail 89-D9: LICENCE britanico y COPYING@master). curl -sI es 403 aqui: se usa -o /dev/null -w.
GRAFIAS=(LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.txt \
         LICENSE-MIT LICENSE-APACHE license license.md License License.md NOTICE COPYRIGHT)
RAMAS=(main master)
for slug in "$@"; do
  found=""
  for rama in "${RAMAS[@]}"; do
    for g in "${GRAFIAS[@]}"; do
      url="https://raw.githubusercontent.com/$slug/$rama/$g"
      code=$(curl -s -o /tmp/lic167.$$ -w '%{http_code}' "$url")
      if [ "$code" = "200" ]; then
        bytes=$(wc -c < /tmp/lic167.$$)
        fam=$(tr 'A-Z' 'a-z' < /tmp/lic167.$$ | tr -d '\r' | tr '\n' ' ')
        case "$fam" in
          *"apache license"*)            f="Apache-2.0";;
          *"gnu affero"*)                f="AGPL";;
          *"gnu lesser"*)                f="LGPL";;
          *"gnu general public"*)        f="GPL";;
          *"mit license"*|*"permission is hereby granted, free of charge"*) f="MIT";;
          *"bsd"*|*"redistribution and use in source and binary"*) f="BSD";;
          *"mozilla public"*)            f="MPL";;
          *"creative commons"*)          f="CC";;
          *"unlicense"*|*"public domain"*) f="Unlicense/PD";;
          *)                             f="SIN_FAMILIA_RECONOCIDA";;
        esac
        echo -e "$slug\t$rama/$g\t$bytes\t$f"
        found=1; break 2
      fi
    done
  done
  [ -z "$found" ] && echo -e "$slug\t-\t0\tNINGUNA_EN_32_SONDAS"
  rm -f /tmp/lic167.$$
done
