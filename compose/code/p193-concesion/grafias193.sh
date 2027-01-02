#!/bin/bash
# pasada 193 -- 193-P6: barrido ANCHO de grafias sobre la poblacion solo-fichero-ausente.
# 89-D9 de retail: 4 grafias no es evidencia de ausencia.  193-D1: -sI tiene exito en falso.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p193-concesion
if [ "$(pgrep -cf 'grafias193.sh')" -gt 2 ]; then echo "YA CORRIENDO (191-D3)"; exit 1; fi

GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENSE.rst LICENCE LICENCE.md LICENCE.txt COPYING COPYING.md COPYING.txt license license.md license.txt LICENSE-MIT LICENSE-APACHE MIT-LICENSE MIT-LICENSE.txt UNLICENSE LICENSE.code NOTICE"
est(){ curl -s -o /dev/null -w '%{http_code}' --max-time 12 "$1" </dev/null; }   # 193-D1

# CONTROLES EN LA MISMA CORRIDA (189-D1)
echo -e "CTL+\tvalhalla/valhalla\tLICENSE.md\t$(est https://raw.githubusercontent.com/valhalla/valhalla/HEAD/LICENSE.md)" > "$OUT/grafias193.tsv"
echo -e "CTL-\tvalhalla/valhalla\tNO_SUCH_xyz.md\t$(est https://raw.githubusercontent.com/valhalla/valhalla/HEAD/NO_SUCH_xyz.md)" >> "$OUT/grafias193.tsv"

n=0
while read -r slug; do
  n=$((n+1)); hit=""
  for rama in HEAD master; do
    for g in $GRAFIAS; do
      c=$(est "https://raw.githubusercontent.com/$slug/$rama/$g")
      if [ "$c" = "200" ]; then hit="$rama/$g"; break; fi
    done
    [ -n "$hit" ] && break
  done
  if [ -n "$hit" ]; then echo -e "CONCEDE\t$slug\t$hit\t200" >> "$OUT/grafias193.tsv"
  else echo -e "NADA\t$slug\t-\t-" >> "$OUT/grafias193.tsv"; fi
  [ $((n % 20)) -eq 0 ] && echo "... $n"
done < "$OUT/solo_fichero84.txt"
echo "FIN n=$n"
