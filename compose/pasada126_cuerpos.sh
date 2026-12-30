#!/bin/bash
# pasada 126 (travel) -- 126-P3 y 126-P4.
# Re-lee EL CUERPO de los 5 ficheros que `pasada125_cardinalidad.sh` rechazo POR LA
# GRAFIA DE LA RUTA, y aplica:
#   126-P3: regla de la nominacion 2 -> "titulo nombra familia Y tamano >= 400 B => CONCEDE"
#   126-P4: familia() con ventana de titulo de 8 lineas CONTRA 15 lineas
# El estrato NO se transcribe a mano: se EXTRAE de pasada125_cardinalidad.tsv
# (leccion de Patron 240 / 125-M1 -- el fallo que esta misma pasada esta midiendo).
# curl -sI es 403 en este entorno (16.ª pasada): se usa -o /dev/null -w '%{http_code}'.
set -u
cd "$(dirname "$0")/.." || exit 1
TSV="compose/pasada125_cardinalidad.tsv"
OUT="compose/pasada126_cuerpos.tsv"
DIR="compose/pasada126_cuerpos"
mkdir -p "$DIR"

familia_ventana() {  # $1 = texto, $2 = n lineas de ventana
  local t; t="$(printf '%s' "$1" | head -"$2")"
  case "$t" in
    *"PolyForm"*)                       echo "PolyForm"; return;;
    *"GNU AFFERO"*|*"GNU Affero"*)      echo "AGPL-3.0"; return;;
    *"GNU LESSER"*|*"Lesser General"*)  echo "LGPL"; return;;
    *"GNU GENERAL"*|*"GNU General"*)    echo "GPL"; return;;
    *"Apache License"*)                 echo "Apache-2.0"; return;;
    *"MIT License"*|*"MIT licence"*)    echo "MIT"; return;;
    *"BSD"*)                            echo "BSD"; return;;
    *"Mozilla Public"*)                 echo "MPL-2.0"; return;;
    *"Eclipse Public"*)                 echo "EPL-2.0"; return;;
    *"Open Software License"*)          echo "OSL-3.0"; return;;
    *"Academic Free License"*)          echo "AFL-3.0"; return;;
    *"European Union Public"*)          echo "EUPL"; return;;
    *"Creative Commons"*)               echo "CC"; return;;
    *"ISC License"*)                    echo "ISC"; return;;
    *"Unlicense"*|*"UNLICENSE"*)        echo "Unlicense"; return;;
    *"Business Source"*)                echo "BUSL"; return;;
  esac
  case "$t" in
    *MIT*) echo "MIT?";; *Apache*) echo "Apache?";; *) echo "DESCONOCIDA";;
  esac
}

printf 'slug\trama\truta\thttp\tbytes\tfam_8\tfam_15\tcambia_ventana\ttitulo_nombra_familia\tCONCEDE_regla_nom2\tveredicto_125\n' > "$OUT"

# El estrato sale del TSV, no de una lista escrita a mano.
awk -F'\t' '$5 ~ /^NO_CONCESION/ {print $1"\t"$2"\t"$4"\t"$5}' "$TSV" | while IFS=$'\t' read -r SLUG RAMA RUTA V125; do
  URL="https://raw.githubusercontent.com/$SLUG/$RAMA/$RUTA"
  F="$DIR/$(printf '%s' "$SLUG/$RUTA" | tr '/' '_')"
  CODE="$(curl -s -m 25 -o "$F" -w '%{http_code}' "$URL")"
  if [ "$CODE" != "200" ]; then
    printf '%s\t%s\t%s\t%s\t-\t-\t-\t-\t-\t-\t%s\n' "$SLUG" "$RAMA" "$RUTA" "$CODE" "$V125" >> "$OUT"
    continue
  fi
  TXT="$(cat "$F")"
  B=$(wc -c < "$F" | tr -d ' ')
  F8="$(familia_ventana "$TXT" 8)"
  F15="$(familia_ventana "$TXT" 15)"
  CAMBIA=no; [ "$F8" != "$F15" ] && CAMBIA="SI"
  # "el titulo nombra una familia" = la ventana de 15 resuelve a algo FIRME
  NOMBRA=no
  case "$F15" in DESCONOCIDA|"MIT?"|"Apache?") NOMBRA=no;; *) NOMBRA="SI";; esac
  CONC=no
  if [ "$NOMBRA" = "SI" ] && [ "$B" -ge 400 ]; then CONC="SI"; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$SLUG" "$RAMA" "$RUTA" "$CODE" "$B" "$F8" "$F15" "$CAMBIA" "$NOMBRA" "$CONC" "$V125" >> "$OUT"
done
column -t -s$'\t' "$OUT"
echo
echo "--- 126-P3: pasan a CONCEDER (bar >= 2) ---"
awk -F'\t' 'NR>1 && $10=="SI"' "$OUT" | wc -l
echo "--- 126-P4: cambian de familia al pasar 8 -> 15 lineas (bar >= 1) ---"
awk -F'\t' 'NR>1 && $8=="SI"' "$OUT" | wc -l
