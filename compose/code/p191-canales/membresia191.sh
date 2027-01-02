#!/bin/bash
# pasada 191 -- 191-P6. Pertenencia al censo SIEMPRE con -i (188-D5).
# Control positivo Y negativo en la MISMA corrida (189-D1).
KB=${KB:-/home/user/travel-kb}; cd "$KB"
CENSO=compose/code/p191-vocabulario/pob191_slugs.tsv
# CONTROL POSITIVO: un slug que SI esta en censo debe dar EN-CENSO
# CONTROL NEGATIVO: un slug inventado debe dar NUEVO
for ctl in "odoo/odoo:espera_EN-CENSO" "zzz-nope-zzz/zzz-nope-zzz:espera_NUEVO"; do
  s=${ctl%%:*}; exp=${ctl##*:}
  if grep -qiE "^${s}	" "$CENSO"; then r=EN-CENSO; else r=NUEVO; fi
  echo "CTRL $s -> $r ($exp)"
done
echo "---"
while read -r s; do
  [ -z "$s" ] && continue
  if grep -qiE "^${s}	" "$CENSO"; then echo -e "$s\tEN-CENSO"; else echo -e "$s\tNUEVO"; fi
done < compose/code/p191-canales/candidatos191.txt
