#!/usr/bin/env bash
# pasada 190 -- descuento 2 del canal B. EDICION de la sonda de la 189 (187-D1).
# 187-D8: NO EXISTE exige LAS DOS condiciones -- raw 404 Y ls-remote sin HEAD.
# 187-D3: toda sonda de red que alimenta un recuento se REPITE (3 intentos) antes de contar.
# 189-D7: `grep -c` sale 1 con 0 -- aqui no se encadena con &&.
# Salida: slug  head12  raw_status  veredicto
set -u
LISTA="$1"
while read -r s; do
  [ -z "$s" ] && continue
  H=""
  for i in 1 2 3; do
    H=$(timeout 25 git ls-remote "https://github.com/$s" HEAD 2>/dev/null | awk '{print substr($1,1,12)}' | head -1)
    [ -n "$H" ] && break
    sleep 1
  done
  R=""
  for i in 1 2 3; do
    R=$(curl -s -o /dev/null -w '%{http_code}' --max-time 20 "https://raw.githubusercontent.com/$s/HEAD/README.md" 2>/dev/null)
    [ "$R" = "200" ] && break
    sleep 1
  done
  if [ -z "$H" ] && [ "$R" != "200" ]; then V="NO-EXISTE"
  elif [ -z "$H" ]; then V="SIN-HEAD-PERO-RAW"
  elif [ "$R" != "200" ]; then V="HEAD-SIN-RAW"
  else V="EXISTE"; fi
  printf '%s\t%s\t%s\t%s\n' "$s" "${H:--}" "${R:--}" "$V"
done < "$LISTA"
