#!/usr/bin/env bash
# CONTROL de 155-P4, MISMO CODIGO que subdir155.sh. Sin esto, "0 de 456" es indistinguible
# de un instrumento roto (89-D2 de `retail`).
set -uo pipefail
cd "$(dirname "$0")"
: > ctrl_subdir155.tsv
probar() { # slug rama ruta etiqueta
  local url="https://raw.githubusercontent.com/$1/$2/$3"
  local dest="cuerpos155/CTRL_$(echo "$1" | tr '/' '_')__$2__$(echo "$3" | tr '/' '_')"
  local code; code=$(curl -s -o "$dest" -w '%{http_code}' --max-time 20 "$url")
  if [ "$code" = "200" ]; then
    printf '%s\t%s\t%s\t200\t%s B\t%s\n' "$1" "$2" "$3" "$(wc -c < "$dest")" "$4" >> ctrl_subdir155.tsv
  else
    rm -f "$dest"; printf '%s\t%s\t%s\t%s\t-\t%s\n' "$1" "$2" "$3" "$code" "$4" >> ctrl_subdir155.tsv
  fi
}
# POSITIVO: la concesion en SUBDIRECTORIO de la que salio `Patron 361`
probar OpenCPN/OpenCPN master data/license.txt POSITIVO_SUBDIR
# POSITIVO 2: concesiones de RAIZ conocidas, por el mismo codigo
probar odoo/odoo 20.0 LICENSE POSITIVO_RAIZ
probar valhalla/valhalla master LICENSE.md POSITIVO_RAIZ
# NEGATIVO: el repo que la 154 midio 404 en 18 grafias y 2 ramas
probar pydevcasts/travelai main LICENSE NEGATIVO
probar pydevcasts/travelai main data/LICENSE NEGATIVO
