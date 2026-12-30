#!/usr/bin/env bash
# pasada 125 (travel) -- nominacion 1 de la 124: CARDINALIDAD de concesion sobre el
# estrato CONGELADO de 30 slugs (compose/pasada124_estrato.json).
#
# Tres cambios respecto a pasada124_canal_tree0.sh, cada uno con su motivo MEDIDO:
#  1) SIN `head -1`: se leen TODAS las candidatas de la raiz (nominacion 1).
#  2) Lista de grafias EXTRAIDA DE `lector_concesion_v2.py` EN TIEMPO DE EJECUCION,
#     no transcrita a mano (125-M1: la transcripcion de la 124 perdio 14 de 36).
#  3) Se clasifica CONCESION vs NO-CONCESION antes de comparar familias
#     (125-M2: un NOTICE no concede nada; leccion de retail pasada 89).
set -u
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
SALIDA="$RAIZ/compose/pasada125_cardinalidad.tsv"

# --- 2) grafias LEIDAS del modulo, no transcritas ---
GRAFIAS="$(python3 -I -c "
import re
s=open('$RAIZ/compose/lector_concesion_v2.py',encoding='utf-8').read()
m=re.search(r'NOMBRES = \[(.*?)\]',s,re.S)
print('\n'.join(re.findall(r'\"([^\"]+)\"',m.group(1))))
")"
N_GRAFIAS="$(printf '%s\n' "$GRAFIAS" | grep -c .)"

en_grafias() {  # comparacion INSENSIBLE A CAJA (ese era el arreglo de 122-D4)
  local r; r="$(printf '%s' "$1" | tr 'A-Z' 'a-z')"
  printf '%s\n' "$GRAFIAS" | tr 'A-Z' 'a-z' | grep -qx "$r"
}

familia() {  # por LINEA DE TITULO (Patron 236), 8 primeras lineas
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
  case "$t" in
    *MIT*) echo "MIT?";; *Apache*) echo "Apache?";; *) echo "DESCONOCIDA";;
  esac
}

# --- 3) concede o no concede ---
concede() {  # $1 = ruta, $2 = texto  -> "CONCESION" | "NO_CONCESION:<motivo>"
  local r t; r="$(printf '%s' "$1" | tr 'A-Z' 'a-z')"; t="$2"
  case "$r" in
    notice|notice.txt|notice.md)  echo "NO_CONCESION:NOTICE";          return;;
    copyright|copyright.txt)      echo "NO_CONCESION:COPYRIGHT";       return;;
    *.template)                   echo "NO_CONCESION:PLANTILLA_RUTA";  return;;
  esac
  # cuerpo de fichero-parametro de plantilla de GitHub (leccion retail p89)
  if printf '%s' "$t" | head -5 | grep -qE '^(YEAR|COPYRIGHT HOLDER)[: ]'; then
    echo "NO_CONCESION:FICHERO_PARAMETRO"; return
  fi
  echo "CONCESION"
}

printf 'slug\trama\tn_candidatas\truta\tconcede\tfamilia\tfuera_de_grafias\n' > "$SALIDA"
echo "grafias leidas de lector_concesion_v2.py: $N_GRAFIAS" >&2

python3 -I -c "
import json
d=json.load(open('$RAIZ/compose/pasada124_estrato.json'))
for e in d['estrato_30']: print(e['slug']+'\t'+e['licencia_publicada'])
" | while IFS=$'\t' read -r S PUB; do
  SYM="$(git ls-remote --symref "https://github.com/$S" HEAD 2>/dev/null | head -1)"
  if [ -z "$SYM" ]; then
    printf '%s\t-\t-1\t-\tNO_RESUELVE\t-\t-\n' "$S" >> "$SALIDA"; continue
  fi
  RAMA="$(printf '%s' "$SYM" | sed -n 's|^ref: refs/heads/\([^\t ]*\).*|\1|p')"
  [ -z "$RAMA" ] && RAMA="HEAD"

  D="$(mktemp -d)"
  if ! git clone -q --filter=tree:0 --no-checkout --depth 1 --branch "$RAMA" \
        "https://github.com/$S" "$D" 2>/dev/null; then
    printf '%s\t%s\t-1\t-\tCLON_FALLA\t-\t-\n' "$S" "$RAMA" >> "$SALIDA"
    rm -rf "$D"; continue
  fi

  RUTAS="$(git -C "$D" ls-tree HEAD 2>/dev/null | awk '$2=="blob"{for(i=4;i<=NF;i++)printf "%s%s",$i,(i<NF?" ":"\n")}')"
  # SIN head -1: TODAS las candidatas de la raiz
  CAND="$(printf '%s\n' "$RUTAS" | grep -iE '^(.*licen[cs]e.*|copying.*|notice.*|unlicen[cs]e.*|mit-licen[cs]e.*|copyright.*)$')"
  N="$(printf '%s\n' "$CAND" | grep -c .)"

  if [ "$N" -eq 0 ]; then
    printf '%s\t%s\t0\t-\tSIN_CONCESION_EN_RAIZ\t-\t-\n' "$S" "$RAMA" >> "$SALIDA"
    rm -rf "$D"; continue
  fi

  printf '%s\n' "$CAND" | while read -r R; do
    [ -z "$R" ] && continue
    TXT="$(git -C "$D" show "HEAD:$R" 2>/dev/null | head -8)"
    CONC="$(concede "$R" "$TXT")"
    if [ "$CONC" = "CONCESION" ]; then FAM="$(familia "$TXT")"; else FAM="-"; fi
    if en_grafias "$R"; then FUERA="no"; else FUERA="SI"; fi
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$S" "$RAMA" "$N" "$R" "$CONC" "$FAM" "$FUERA" >> "$SALIDA"
  done
  rm -rf "$D"
done
echo "--- escrito $SALIDA ---" >&2
