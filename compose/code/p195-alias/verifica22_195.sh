#!/usr/bin/env bash
# `195-P4` (nominacion 4 de la 194): re-verificar por HEAD los 22 pares HEREDADOS de la 192.
# HEAD identico => renombrado.  HEAD distinto => NO es renombrado.
# 187-D3: toda sonda que alimente el recuento se REPITE.  191-D3/D4: pgrep y </dev/null.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p195-alias
if [ "$(pgrep -cf 'verifica22_195.sh')" -gt 2 ]; then echo "YA CORRIENDO (191-D3)"; exit 1; fi
h(){ git ls-remote "https://github.com/$1" HEAD </dev/null 2>/dev/null | awk '{print $1}' | head -1; }
rep(){ a=$(h "$1"); sleep 0.3; b=$(h "$1"); [ "$a" = "$b" ] && echo "$a" || echo "INESTABLE"; }

# CONTROLES EN LA MISMA CORRIDA (189-D1), el positivo re-verificado (Patron 488)
cp1=$(rep pytorch/torchrec); cp2=$(rep meta-pytorch/torchrec)
cn1=$(rep valhalla/valhalla); cn2=$(rep graphhopper/graphhopper)
{ echo -e "CTL+\tpytorch/torchrec\tmeta-pytorch/torchrec\t$cp1\t$cp2\t$([ -n "$cp1" ] && [ "$cp1" = "$cp2" ] && echo IGUAL || echo DISTINTO)"
  echo -e "CTL-\tvalhalla/valhalla\tgraphhopper/graphhopper\t$cn1\t$cn2\t$([ "$cn1" = "$cn2" ] && echo IGUAL || echo DISTINTO)"
} > "$OUT/verifica22_195.tsv"
[ -n "$cp1" ] && [ "$cp1" = "$cp2" ] || { echo "CONTROL POSITIVO ROTO: $cp1 vs $cp2"; exit 1; }
[ "$cn1" = "$cn2" ] && { echo "CONTROL NEGATIVO ROTO: iguales"; exit 1; }
echo "controles OK (positivo IGUAL, negativo DISTINTO, misma corrida)"

n=0
while IFS=$'\t' read -r grupo viejo nuevo resto; do
  n=$((n+1))
  hv=$(rep "$viejo"); hn=$(rep "$nuevo")
  if [ -z "$hv" ] || [ -z "$hn" ] || [ "$hv" = "INESTABLE" ] || [ "$hn" = "INESTABLE" ]; then v=NO_RESUELVE
  elif [ "$hv" = "$hn" ]; then v=RENOMBRADO
  else v=NO_RENOMBRADO; fi
  echo -e "$v\t$viejo\t$nuevo\t$hv\t$hn" >> "$OUT/verifica22_195.tsv"
  echo "  $n/22 $v  $viejo -> $nuevo"
done < <(tail -n +2 compose/code/p192-renombrados/correcciones192.tsv)
echo "FIN n=$n"
