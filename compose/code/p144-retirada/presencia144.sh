#!/bin/bash
# `144-P7` / `144-P8` -- presencia en los 8 ficheros de contenido.
# `Patron 304`: los controles van POR LA MISMA FUNCION que produce el numero.
# CERO RED.
cd "$(dirname "$0")/../../.." || exit 1
F=(agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
   verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md)

celdas() { grep -F -c -- "$1" "${F[@]}" 2>/dev/null | awk -F: '{s+=$2} END{print s+0}'; }

echo "=== CONTROLES, IMPRESOS ANTES DEL VEREDICTO (misma funcion celdas()) ==="
for p in Qloapps/QloApps public-transport/transitous; do
  printf "   POS  %-45s %s celdas   (debe ser >0)\n" "$p" "$(celdas "$p")"
done
for n in gmilano/no-existe-144-alpha fictional-org/repo-inventado-144; do
  printf "   NEG  %-45s %s celdas   (debe ser 0)\n" "$n" "$(celdas "$n")"
done
echo

echo "=== SLUGS DEVUELTOS POR LAS 4 CONSULTAS GLOBALES ==="
printf '%-48s %8s  %s\n' "slug" "celdas" "veredicto"
while read -r s; do
  [ -z "$s" ] && continue
  c=$(celdas "$s")
  if [ "$c" -gt 0 ]; then v="YA EN FILA"; else v="*** NUEVO ***"; fi
  printf '%-48s %8s  %s\n' "$s" "$c" "$v"
done < "$(dirname "$0")/globales144.txt"
