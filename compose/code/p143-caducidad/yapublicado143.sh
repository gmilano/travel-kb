#!/usr/bin/env bash
# Nominacion 5 de la 142 / `Patron 300`, APLICADA: antes de numerar un patron se mide si el
# canal YA esta publicado. Un contador que solo sube certifica novedad sin comprobarla.
set -u
cd "$(cd "$(dirname "$0")/../../.." && pwd)"
TODO="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
mide() {
  printf '%-58s patterns.md=%-4s KB=%s\n' "$1" \
    "$(grep -ciE "$2" compose/patterns.md)" "$(grep -ciE "$2" $TODO | awk -F: '{s+=$2} END{print s+0}')"
}
echo "=== ¿YA ESTA PUBLICADO? (coincidencias del CONCEPTO, no del numero) ==="
mide "C1 bar cuenta PRESENCIA y la pregunta era CADUCIDAD"   'mide el sustantivo|sustantivo equivocado|cuenta presencia'
mide "C2 vocabulario de CODIGO ciego a familias de DATOS"    'CC0.*vocabulario|vocabulario.*CC0|familias de datos|vocabulario de familias'
mide "C3 control positivo anclado en un DEFECTO ya arreglado" 'control positivo.*arregl|ancl.*defecto|control.*caduca'
mide "C4 control que no atraviesa la ruta que da el numero"  'misma ruta de c.digo|no atraviesa|ruta que produce'
mide "C5 primera linea de curl -sI = respuesta del PROXY"    'Connection Established|CONNECT|proxy'
mide "C6 ausencia caducada resuelve a licencia MAS restrictiva" 'm.s restrictiva|direcci.n restrictiva'
mide "C7 pasada con todas las cotas en ACIERTO = bars anchos" 'todas las cotas|bar.*ancho|demasiado ancho'
echo
echo "=== Patrones existentes cuyo TITULO toca estos ejes (se leen antes de numerar) ==="
grep -nE '^## Patrón [0-9]+' compose/patterns.md | grep -iE 'control|vocabular|ancla|proxy|restrictiv|bar|presencia|ausencia' | tail -14
