#!/usr/bin/env bash
# 199-P1: clasifica los slugs a los que esta KB NIEGA el nombre en REDIRIGE / NO_RESUELVE / EXISTE.
# Canal: `git ls-remote --symref`.  La REDIRECCION se lee del aviso de git en stderr
# («warning: redirecting to ...»), que es el unico sitio donde git nombra el destino.
# 191-D3 pgrep antes | 191-D4 </dev/null | 191-D5 cd toplevel | 189-D1 control + y - en la MISMA corrida
set -u
cd "$(git rev-parse --show-toplevel)"
OUT=compose/code/p199-redirige
echo "== pgrep -f git antes del barrido (191-D3) =="
pgrep -f 'git ls-remote' >/dev/null 2>&1 && echo "  HAY UN BARRIDO VIVO -- ABORTA" && exit 1
echo "  limpio"
echo
sonda () { # $1 = slug
  local s="$1" rc ref red
  local e; e=$(mktemp); local o; o=$(mktemp)
  GIT_TERMINAL_PROMPT=0 timeout 25 git ls-remote --symref "https://github.com/$s" HEAD >"$o" 2>"$e" </dev/null
  rc=$?
  red=$(grep -oE 'redirecting to https://github\.com/[^ ]+' "$e" | head -1 | sed 's#.*github\.com/##; s#\.git/\?$##' || true)
  ref=$(head -1 "$o" | tr '\t' ' ')
  if   [ $rc -ne 0 ];                           then echo -e "$s\tNO_RESUELVE\t$rc\t-\t$(head -1 "$e" | cut -c1-60)"
  elif [ -n "$red" ] && [ "${red,,}" != "${s,,}" ]; then echo -e "$s\tREDIRIGE\t$rc\t$red\t$ref"
  else                                               echo -e "$s\tEXISTE\t$rc\t-\t$ref"; fi
  rm -f "$e" "$o"
}
echo "== CONTROLES ESCRITOS A MANO, en la MISMA corrida (189-D1 / 196-D1) =="
echo -e "slug\tveredicto\trc\tdestino\tnota" > "$OUT/controles199.tsv"
sonda "valhalla/valhalla"                 >> "$OUT/controles199.tsv"   # POSITIVO: debe EXISTE
sonda "gmilano/este-repo-no-existe-199"   >> "$OUT/controles199.tsv"   # NEGATIVO: debe NO_RESUELVE
sonda "facebook/prophet"                  >> "$OUT/controles199.tsv"   # POSITIVO DE REDIRECCION conocido (meta/prophet)
column -t -s$'\t' "$OUT/controles199.tsv"
CP=$(awk -F'\t' '$1=="valhalla/valhalla"            && $2=="EXISTE"{print "OK"}'      "$OUT/controles199.tsv")
CN=$(awk -F'\t' '$1=="gmilano/este-repo-no-existe-199" && $2=="NO_RESUELVE"{print "OK"}' "$OUT/controles199.tsv")
CR=$(awk -F'\t' '$1=="facebook/prophet"             && $2=="REDIRIGE"{print "OK"}'    "$OUT/controles199.tsv")
echo
echo "  CTL+ existe      : ${CP:-FALLA}"
echo "  CTL- no resuelve : ${CN:-FALLA}"
echo "  CTL~ redirige    : ${CR:-FALLA}   (si FALLA, el canal NO distingue REDIRIGE y la cota NO se puntua)"
[ "${CP:-}" = OK ] && [ "${CN:-}" = OK ] || { echo "CONTROL REVENTADO -- ABORTA"; exit 1; }
echo
echo "== LOS 18 DE LA POBLACION SELLADA =="
echo -e "slug\tveredicto\trc\tdestino\tnota" > "$OUT/redirige199.tsv"
python3 -I -c "import json;print('\n'.join(json.load(open('compose/code/p199-redirige/poblacion199.json'))['poblacion']))" \
 | while read -r s; do sonda "$s" >> "$OUT/redirige199.tsv"; done
column -t -s$'\t' "$OUT/redirige199.tsv"
echo
echo "== RECUENTO =="
tail -n +2 "$OUT/redirige199.tsv" | awk -F'\t' '{c[$2]++} END{for(k in c) printf "  %-12s %d\n", k, c[k]}'
echo "  sondas totales: $(( $(tail -n +2 "$OUT/redirige199.tsv" | wc -l) + 3 ))  (presupuesto sellado <= 40)"
echo "FIN"
