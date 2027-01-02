#!/bin/bash
# pasada 189 -- 189-P3: el DAÑO REAL de la caja del censo.
# Resuelve el `full_name` de una muestra SISTEMATICA del censo y lo compara
# caracter a caracter con lo censado.
#   - `git ls-remote` NO sirve: no devuelve el nombre (nominacion 3).
#   - 188-D5 / Patron 476: toda comprobacion de pertenencia al censo va con -i.
#   - 187-D3: toda sonda de red que alimente un recuento se REPITE antes de contar.
#   - 188-D4: el ERROR del canal se distingue de la senyal; nunca se cuenta como dato.
CENSO=/tmp/travel-kb/compose/code/p171-descubre/censo_total.txt
PASO=${1:-10}
OUT=caja189.tsv

resuelve() {
  local s=$1 out k
  for k in 1 2 3 4 5 6; do
    out=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.items[0].full_name' 2>&1)
    if [[ "$out" =~ ^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$ ]]; then echo "$out"; return; fi
    if [ "$out" = "null" ] || [ -z "$out" ]; then echo NO-INDEXADO; return; fi
    if grep -qE 'HTTP 422' <<<"$out"; then echo E422; return; fi
    if grep -qiE 'rate limit|secondary|abuse|HTTP 403|HTTP 429' <<<"$out"; then sleep 25; continue; fi
    echo ERR; return
  done
  echo AGOTADO
}

printf 'censado\tfull_name\tveredicto\n' > $OUT
awk -v p="$PASO" 'NR%p==1' "$CENSO" | while read -r s; do
  [ -z "$s" ] && continue
  f=$(resuelve "$s")
  if [[ "$f" == */* ]]; then
    if [ "$f" = "$s" ]; then v=IGUAL
    elif [ "$(printf '%s' "$f" | tr 'A-Z' 'a-z')" = "$(printf '%s' "$s" | tr 'A-Z' 'a-z')" ]; then v=SOLO-CAJA
    else v=OTRO-NOMBRE; fi
  else v=$f; fi
  printf '%s\t%s\t%s\n' "$s" "$f" "$v" >> $OUT
  sleep 2
done
echo "FIN: $(( $(wc -l < $OUT) - 1 )) slugs resueltos"
