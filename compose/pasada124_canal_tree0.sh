#!/usr/bin/env bash
# pasada 124 (travel) -- canal `--filter=tree:0` (Receta P123-3) sobre el
# estrato CONGELADO de 30 slugs (compose/pasada124_estrato.json).
# Mide 124-P2 (familia distinta de la publicada) y 124-P3 (ruta fuera de las
# 21 grafias del lector v2).
set -u
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SALIDA="$RAIZ/compose/pasada124_canal_tree0.tsv"

# Las 21 grafias EXACTAS leidas de compose/lector_concesion_v2.py
GRAFIAS="COPYING COPYING.LESSER COPYING.TXT COPYING.md COPYING.txt LICENCE
LICENCE.TXT LICENCE.md LICENCE.txt LICENSE LICENSE-APACHE LICENSE-MIT
LICENSE.LESSER LICENSE.TXT LICENSE.code LICENSE.md LICENSE.rst LICENSE.txt
MIT-LICENSE MIT-LICENSE.txt NOTICE UNLICENSE"

en_grafias() {  # $1 = ruta; exacta, sensible a mayusculas como el lector v2
  local r="$1" g
  for g in $GRAFIAS; do [ "$r" = "$g" ] && return 0; done
  return 1
}

familia() {  # $1 = texto; devuelve familia por el TITULO, mirando 8 primeras lineas (Patron 236)
  local t; t="$(printf '%s' "$1" | head -8)"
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
  # fallback: token suelto en las 8 primeras lineas
  case "$t" in
    *MIT*) echo "MIT?";; *Apache*) echo "Apache?";; *) echo "DESCONOCIDA";;
  esac
}

printf 'slug\trama\testado\truta_concesion\tfuera_de_21\tfamilia_leida\tlicencia_publicada\tcambia\n' > "$SALIDA"

python3 -I -c "
import json,sys
d=json.load(open('$RAIZ/compose/pasada124_estrato.json'))
for e in d['estrato_30']: print(e['slug']+'\t'+e['licencia_publicada'])
" | while IFS=$'\t' read -r S PUB; do
  # 1) existencia + rama por defecto
  SYM="$(git ls-remote --symref "https://github.com/$S" HEAD 2>/dev/null | head -1)"
  if [ -z "$SYM" ]; then
    printf '%s\t-\tNO_RESUELVE\t-\t-\t-\t%s\t?\n' "$S" "$PUB" >> "$SALIDA"; continue
  fi
  RAMA="$(printf '%s' "$SYM" | sed -n 's|^ref: refs/heads/\([^\t ]*\).*|\1|p')"
  [ -z "$RAMA" ] && RAMA="HEAD"

  # 2) clon tree:0, SIN blobs, en su propio directorio nuevo y vacio
  D="$(mktemp -d)"
  if ! git clone -q --filter=tree:0 --no-checkout --depth 1 --branch "$RAMA" \
        "https://github.com/$S" "$D" 2>/dev/null; then
    printf '%s\t%s\tCLON_FALLA\t-\t-\t-\t%s\t?\n' "$S" "$RAMA" "$PUB" >> "$SALIDA"
    rm -rf "$D"; continue
  fi

  # 3) listado de RAIZ, solo blobs
  RUTAS="$(git -C "$D" ls-tree HEAD 2>/dev/null | awk '$2=="blob"{for(i=4;i<=NF;i++)printf "%s%s",$i,(i<NF?" ":"\n")}')"
  CAND="$(printf '%s\n' "$RUTAS" | grep -iE '^(.*licen[cs]e.*|copying.*|notice.*|unlicen[cs]e.*|mit-licen[cs]e.*)$' | head -4)"

  if [ -z "$CAND" ]; then
    printf '%s\t%s\tSIN_CONCESION_EN_RAIZ\t-\t-\t-\t%s\t?\n' "$S" "$RAMA" "$PUB" >> "$SALIDA"
    rm -rf "$D"; continue
  fi

  # 4) primera candidata: leer titulo (UN blob a demanda)
  R="$(printf '%s\n' "$CAND" | head -1)"
  TXT="$(git -C "$D" show "HEAD:$R" 2>/dev/null | head -8)"
  FAM="$(familia "$TXT")"
  if en_grafias "$R"; then FUERA="no"; else FUERA="SI"; fi
  # normalizar publicada para comparar familia
  PN="$(printf '%s' "$PUB" | tr 'a-z' 'A-Z' | sed 's/-\?2\.\?0\?$//; s/-\?3\.\?0\?$//')"
  FN="$(printf '%s' "$FAM" | tr 'a-z' 'A-Z' | sed 's/-\?2\.\?0\?$//; s/-\?3\.\?0\?$//; s/?$//')"
  if [ "$PN" = "$FN" ]; then CAMBIA="no"; else CAMBIA="SI"; fi
  printf '%s\t%s\tOK\t%s\t%s\t%s\t%s\t%s\n' "$S" "$RAMA" "$R" "$FUERA" "$FAM" "$PUB" "$CAMBIA" >> "$SALIDA"
  rm -rf "$D"
done
echo "--- escrito $SALIDA ---"
