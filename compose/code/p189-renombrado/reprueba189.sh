#!/bin/bash
# pasada 189 -- control de repeticion de `187-D3` sobre los disparos de firma189.tsv.
# Un disparo es `raw`=200 Y search en {422, 0}. Se re-prueba hasta 3 veces:
# si ALGUNA vuelta devuelve total_count >= 1, el disparo era TRANSITORIO.
# `188-D3`: la salida de `gh api --jq` se pasa por un parseador que distingue
# ERROR de DATO, porque `--jq` vuelca el JSON del 422 en el campo.
IN=firma189.tsv
printf 'slug\tint1\tint2\tint3\tveredicto\n' > reprueba189.tsv
awk -F'\t' 'NR>1 && $2==200 && ($3=="422"||$3=="0"){print $1}' "$IN" | while read -r s; do
  a=(); 
  for k in 1 2 3; do
    t=$(gh api -X GET search/repositories -f q="repo:$s" 2>/dev/null | python3 -I -c 'import sys,json
try:
  d=json.load(sys.stdin)
  print(d["total_count"] if "total_count" in d else ("422" if str(d.get("status"))=="422" else "ERR"))
except Exception: print("ERR")')
    [ -z "$t" ] && t=ERR
    a+=("$t"); sleep 3
  done
  # 189: EDICION de la version 188, que contaba ERR como PERSISTE. `188-D4`:
  # un ERROR del canal no es senyal. Ahora ERR se separa y no se puede leer
  # como persistencia.
  v=PERSISTE
  for x in "${a[@]}"; do case "$x" in 422|0) ;; ERR) v=ERR-INDETERMINADO;; *) v=TRANSITORIO;; esac; done
  printf '%s\t%s\t%s\t%s\t%s\n' "$s" "${a[0]}" "${a[1]}" "${a[2]}" "$v" >> reprueba189.tsv
done
echo "FIN: $(( $(wc -l < reprueba189.tsv) - 1 )) disparos re-probados"
