#!/usr/bin/env bash
# Descarga el fichero de concesion de cada slug. 13 grafias x 2 ramas, se detiene en el primer 200.
# curl -sI es 403 en este entorno (17 pasadas): se usa -o ... -w '%{http_code}'.
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.txt LICENSE-MIT LICENSE.rst license COPYING.LESSER LICENSE-APACHE"
RAMAS="main master"
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  safe=$(echo "$slug" | tr '/' '_')   # 169-D1: tr es un mapa de caracteres
  hit=""
  for rama in $RAMAS; do
    for g in $GRAFIAS; do
      code=$(curl -s -o "cuerpos/$safe" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$rama/$g" 2>/dev/null)
      if [ "$code" = "200" ]; then hit="$rama/$g"; break 2; fi
    done
  done
  if [ -n "$hit" ]; then
    bytes=$(wc -c < "cuerpos/$safe")
    echo -e "$slug\t$hit\t$bytes"
  else
    rm -f "cuerpos/$safe"
    echo -e "$slug\tSIN_CONCESION\t0"
  fi
done < filas50.txt
