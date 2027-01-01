#!/usr/bin/env bash
# 167-P1 - nominacion 1 de la 166, literal: sondear UNO A UNO y REGISTRAR EL CODIGO HTTP.
# La 166 dejo la regla ("un slug sin fila NO es un slug muerto") sin medir la tasa.
# El sondeo NO puede ser la consulta por lotes que los omitio: aqui es git ls-remote, por slug.
while read -r slug; do
  [ -z "$slug" ] && continue
  code=$(curl -s -o /dev/null -w '%{http_code}' "https://github.com/$slug")
  if git ls-remote "https://github.com/$slug" HEAD >/dev/null 2>&1; then vivo=VIVO; else vivo=NO_RESUELVE; fi
  echo -e "$slug\t$code\t$vivo"
done < "$1"
