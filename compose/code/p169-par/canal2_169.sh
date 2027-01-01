#!/usr/bin/env bash
# CANAL 2 (169-P5): search/repositories por NOMBRE con el owner suelto.
# Guardia de TRES estados (168-P5): 422 != total_count:0 bien formado != fila.
for nombre in "$@"; do
  repo="${nombre##*/}"
  out=$(gh api -X GET search/repositories -f q="${repo} in:name" -f per_page=50 2>&1)
  if echo "$out" | grep -q '"total_count"'; then
    tc=$(echo "$out" | python3 -I -c 'import json,sys; print(json.load(sys.stdin)["total_count"])' 2>/dev/null)
    if [ "$tc" = "0" ]; then
      echo -e "${nombre}\tESTADO_CERO_BIEN_FORMADO\ttotal_count=0"
    else
      hit=$(echo "$out" | python3 -I -c '
import json,sys
d=json.load(sys.stdin); t=sys.argv[1].lower()
for r in d["items"]:
    if r["full_name"].lower()==t:
        print("FILA\t%s\t%s*\tpush=%s\tarchived=%s\tlic=%s"%(r["full_name"],r["stargazers_count"],r["pushed_at"][:10],r["archived"],(r.get("license") or {}).get("spdx_id")))
        break
else:
    print("ESTADO_CERO_BIEN_FORMADO\tno esta entre %d resultados de in:name"%len(d["items"]))
' "$nombre")
      echo -e "${nombre}\t${hit}"
    fi
  elif echo "$out" | grep -qi '422'; then
    echo -e "${nombre}\tESTADO_422\tno indexado / renombrado (tumba el lote)"
  else
    echo -e "${nombre}\tESTADO_DESCONOCIDO\t$(echo "$out" | head -c 120)"
  fi
done
