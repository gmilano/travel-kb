#!/usr/bin/env bash
# 197-P4: extraer, de cada uno de los 30 instrumentos, las lineas que definen su CONTROL,
# para adjudicar A MANO (190-P1) si el control positivo se TOMO DEL DATO o se ESCRIBIO A MANO.
cd "$(git rev-parse --show-toplevel)" || exit 1
for f in $(grep -lE 'CTL\+|control positivo|CONTROL|POSITIVO' compose/code/p19[0-6]-*/*.py compose/code/p19[0-6]-*/*.sh 2>/dev/null | sort); do
  echo "######## $f"
  grep -nE 'CTL\+|CTL-|control positivo|CONTROL|POSITIVO|casos? ?=|next\(|\[0\]|head -1|sort \| head|first|primer' "$f" | head -8
done
echo "FIN"
