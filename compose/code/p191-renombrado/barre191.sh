#!/bin/bash
# pasada 191 -- 191-P3: firma de renombrado sobre los 191 slugs de FILA PUBLICADA mencionados >= 6x.
cd "$(git rev-parse --show-toplevel)" || exit 1
# EDICION de barre187.sh (187-D1: se edita el instrumento, no se reescribe el recorrido).
# Cambios, uno a uno:
#   1) SKIP: el recorrido era `head -n N`; ahora es `sed -n "$((SKIP+1)),$((SKIP+N))p"`
#      -- la 187 cerro en la linea 320 del censo, asi que SKIP=320.
#   2) 187-D8 / retail 89-D8: `gh api` VACIO ya NO se cuenta como 422. Se distingue
#      HTTP 422 real (la firma) de un 403 de limite de tasa (reintento) y de
#      cualquier otro error (ERR). Contar un error de la API como firma era
#      convertir el limite de 30/min en 600 falsos disparos.
#   3) Ritmo: `search/repositories` son 30/min. Pausa de 2 s por slug.
CENSO=compose/code/p191-renombrado/poblacion191.txt
SKIP=${1:-0}
N=${2:-999}
OUT=compose/code/p191-renombrado/firma191.tsv

# Devuelve: un entero (total_count), 422 (firma), ERR o AGOTADO. Nunca vacio.
busca() {
  local s=$1 out k
  for k in 1 2 3 4 5 6; do
    out=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.total_count' 2>&1)
    if [[ "$out" =~ ^[0-9]+$ ]]; then echo "$out"; return; fi
    if grep -qE 'HTTP 422' <<<"$out"; then echo 422; return; fi
    if grep -qiE 'rate limit|secondary|abuse|HTTP 403|HTTP 429' <<<"$out"; then sleep 25; continue; fi
    echo ERR; return
  done
  echo AGOTADO
}

{ echo "== CONTROLES (189-D1) =="
  for c in graphhopper/graphhopper nonexistent-owner-zzz/nonexistent-repo-zzz; do
    echo "  ctrl $c raw=$(curl -s -o /dev/null -w "%{http_code}" --max-time 15 "https://raw.githubusercontent.com/$c/HEAD/README.md") search=$(busca "$c")"
  done; } 1>&2
printf "slug\traw\tsearch\thead\n" > $OUT
sed -n "$((SKIP+1)),$((SKIP+N))p" "$CENSO" | while read -r s; do
  [ -z "$s" ] && continue
  r=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "https://raw.githubusercontent.com/$s/HEAD/README.md")
  t=$(busca "$s")
  h=""
  if [ "$r" = "200" ] && { [ "$t" = "422" ] || [ "$t" = "0" ]; }; then
    h=$(timeout 25 git ls-remote "https://github.com/$s" HEAD 2>/dev/null | awk '{print substr($1,1,12)}')
    [ -z "$h" ] && h="SIN-HEAD"
  fi
  printf '%s\t%s\t%s\t%s\n' "$s" "$r" "$t" "$h" >> $OUT
  sleep 2
done
echo "FIN: $(( $(wc -l < $OUT) - 1 )) slugs barridos"
