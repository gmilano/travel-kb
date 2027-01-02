#!/usr/bin/env bash
# `195-P1`, medida: re-correr los 10 candidatos de la 194 contra el INDICE.  CERO RED.
# `195-D3`: la v1 de este mismo fichero usaba igualdad EXACTA en entidades y
# primer-match-gana en capacidades, y fabrico DOS fallos (C2 y C10) sobre un indice que
# SI tenia la entrada.  v2: SUBCADENA y TODOS los matches, ordenados.
# Monotonia (194-D4): pasar de exacto a subcadena solo puede SUBIR el recuento.
cd "$(git rev-parse --show-toplevel)" || exit 1
I=compose/code/p195-indice
cap(){ python3 -I -c "
import json,sys
d=json.load(open('$I/indice195.json')); q=sys.argv[1].lower(); n=0
for k,v in d.items():
    if q in (k+' '+v['se_busca_como']).lower():
        c=v['canonica']; print(f'  CAP  {k}  ->  {c[1]}:{c[2]}'); n+=1
print('  CAP  SIN ENTRADA') if not n else None
" "$1"; }
entq(){ awk -F'\t' -v q="$(echo "$1" | tr 'A-Z' 'a-z')" \
  'index(tolower($2),q){print "  ENT  "$1" ["$2"] "$3" aps -> "$4; f=1} END{if(!f)print "  ENT  SIN ENTRADA"}' \
  "$I/entidades195.tsv" | head -3; }

echo "### C1  clasificar por el cuerpo, no por el titulo";      cap "no por el titulo"
echo "### C2  curl -sI da 200 sobre un 404";                    cap "curl -si"
echo "### C3  wcampbell0x2a/asterix-rs es MIT sin titulo";      entq "wcampbell0x2a/asterix-rs"
echo "### C6  Quittio/quittio sin clasificar";                  entq "quittio/quittio"
echo "### C7  git ls-remote como canal de existencia";          cap "si un repo existe"
echo "### C8  apache/ofbiz no es renombre sino escision";       entq "apache/ofbiz"
echo "### C9  Canada sin estatuto federal; AIDA murio";         entq "aida"
echo "### C10 ONU Turismo: 5 % del PIB regional para 2030";     entq "5 % del pib"
echo "### C11 fechas escalonadas del Reglamento 2024/1689";     entq "2024/1689"
echo "### C12 un detector de marcas estrecho infracuenta";      cap "ya esta marcado como archivado"
