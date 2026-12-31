#!/usr/bin/env bash
# 157-P4 -- sonda de concesion sobre las AUSENCIAS que esta KB publica.
#
# DOS REGLAS COMPRADAS EN LA 156 Y QUE ESTA SONDA RESPETA:
#  (1) NO PARAR EN EL PRIMER 200 (156-D3): todo proyecto LGPL envia tambien un COPYING con
#      texto GPL. Se recogen TODAS las grafias que den 200 y se decide despues.
#  (2) La rama NO se adivina: se resuelve con `git ls-remote --symref` (control: una rama
#      inventada debe dar 404, verificado antes de correr esto).
#
# GRAFIAS: las 5 de la 156 + las CUATRO que la nominacion 3 manda anadir (LICENCE.txt,
# LICENCE.md, COPYING.LESSER, COPYING.LGPL). No se anaden mas: la 156 anadio una y gano una.
DIR="$(dirname "$0")/cuerpos157"; mkdir -p "$DIR"
GRAFIAS="LICENSE LICENSE.md LICENCE COPYING license
LICENCE.txt LICENCE.md COPYING.LESSER COPYING.LGPL"
printf 'slug\trama\tgrafia\tcodigo\tbytes\tsha256_12\ttitulo_primera_linea_no_vacia\n'
while read -r slug <&3; do
  [ -z "$slug" ] && continue
  rama=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null </dev/null \
         | sed -n 's#^ref: refs/heads/\([^\t]*\).*#\1#p' | head -1)
  [ -z "$rama" ] && { printf '%s\t-\t-\tNO_RESUELVE\t-\t-\t-\n' "$slug"; continue; }
  for g in $GRAFIAS; do
    out="$DIR/$(echo "$slug" | tr / _)__$g"
    code=$(curl -s -o "$out" -w "%{http_code}" "https://raw.githubusercontent.com/$slug/$rama/$g" </dev/null)
    if [ "$code" = "200" ]; then
      sz=$(stat -c%s "$out"); sha=$(sha256sum "$out" | cut -c1-12)
      ttl=$(grep -m1 -v '^[[:space:]]*$' "$out" | tr -d '\r' | sed 's/^[[:space:]]*//' | cut -c1-70)
      printf '%s\t%s\t%s\t200\t%s\t%s\t%s\n' "$slug" "$rama" "$g" "$sz" "$sha" "$ttl"
    else
      rm -f "$out"
    fi
  done
done 3<&0
