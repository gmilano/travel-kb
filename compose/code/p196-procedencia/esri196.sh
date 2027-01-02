#!/bin/bash
# pasada 196 -- MEDIDA LATERAL DECLARADA, NO PUNTUA. Resto ejecutable de la nominacion 4:
# el UNICO de los cuatro cuerpos de 14 B que es un repositorio real.
# 20 grafias x 2 ramas, corte al primer 200. 187-D3: cada 200 se RE-SONDA.
cd "$(git rev-parse --show-toplevel)" || exit 1          # 191-D5
OUT=compose/code/p196-procedencia
if [ "$(pgrep -cf 'esri196.sh')" -gt 2 ]; then echo "YA CORRIENDO (191-D3)"; exit 1; fi   # 191-D3
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENSE.rst LICENCE LICENCE.md LICENCE.txt COPYING COPYING.md COPYING.txt license license.md license.txt LICENSE-MIT LICENSE-APACHE MIT-LICENSE MIT-LICENSE.txt UNLICENSE LICENSE.code NOTICE"
est(){ curl -s -o /dev/null -w '%{http_code}' --max-time 12 "$1" </dev/null; }   # 193-D1, 191-D4
# CONTROLES EN LA MISMA CORRIDA (189-D1), el positivo re-verificado (Patron 488)
{ echo -e "CTL+\tvalhalla/valhalla\tLICENSE.md\t$(est https://raw.githubusercontent.com/valhalla/valhalla/HEAD/LICENSE.md)"
  echo -e "CTL-\tvalhalla/valhalla\tNO_SUCH_xyz.md\t$(est https://raw.githubusercontent.com/valhalla/valhalla/HEAD/NO_SUCH_xyz.md)"; } > "$OUT/esri196.tsv"
SLUG="Esri/public-transit-tools"
n=0
for RAMA in HEAD master; do
  for G in $GRAFIAS; do
    C=$(est "https://raw.githubusercontent.com/$SLUG/$RAMA/$G"); n=$((n+1))
    if [ "$C" = "200" ]; then
      C2=$(est "https://raw.githubusercontent.com/$SLUG/$RAMA/$G"); n=$((n+1))   # 187-D3: re-sonda
      echo -e "$SLUG\t$RAMA\t$G\t$C\tRESONDA=$C2" >> "$OUT/esri196.tsv"
      echo "FIN sondas=$n primer_200=$RAMA/$G resonda=$C2" >> "$OUT/esri196.log"; exit 0
    fi
  done
done
echo -e "$SLUG\tHEAD+master\tNADA\t404" >> "$OUT/esri196.tsv"
echo "FIN sondas=$n primer_200=NINGUNO" >> "$OUT/esri196.log"
