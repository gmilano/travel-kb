#!/usr/bin/env bash
# 199-P1 (v2): el canal de git NO delata la redireccion en este entorno (el proxy la resuelve
# y git 2.43 no avisa).  El DIFERENCIAL de DOS canales si:
#   ls-remote rc=0  +  search `repo:` 422  => vivo, pero el nombre NO es el canonico  => REDIRIGE
#   ls-remote rc=0  +  search devuelve >=1 => vivo bajo su propio nombre              => EXISTE
#   ls-remote rc!=0                        => el nombre no resuelve                   => NO_RESUELVE
# Control POSITIVO DE REDIRECCION escrito a mano: facebook/prophet (-> meta/prophet), DISPARA.
set -u; cd "$(git rev-parse --show-toplevel)"; OUT=compose/code/p199-redirige
pgrep -f 'git ls-remote' >/dev/null 2>&1 && { echo "BARRIDO VIVO -- ABORTA"; exit 1; }
clasifica () {
  local s="$1" rc st v
  GIT_TERMINAL_PROMPT=0 timeout 25 git ls-remote "https://github.com/$s" HEAD </dev/null >/dev/null 2>&1; rc=$?
  st=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.total_count' 2>&1 | grep -oE 'HTTP 422|^[0-9]+$' | head -1)
  if   [ $rc -ne 0 ];        then v=NO_RESUELVE
  elif [ "$st" = "HTTP 422" ]; then v=REDIRIGE
  elif [ -n "$st" ];           then v=EXISTE
  else v=INDETERMINADO; fi
  echo -e "$s\t$rc\t${st:-?}\t$v"
}
echo "== CONTROLES A MANO, MISMA CORRIDA (189-D1) =="
{ echo -e "slug\tls_rc\tsearch\tveredicto"; clasifica valhalla/valhalla; clasifica facebook/prophet
  clasifica gmilano/este-repo-no-existe-199; } | tee "$OUT/controles199_v2.tsv" | awk -F'\t' '{printf "  %-34s %-6s %-9s %s\n",$1,$2,$3,$4}'
P=$(awk -F'\t' '$1=="valhalla/valhalla"&&$4=="EXISTE"{print 1}' "$OUT/controles199_v2.tsv")
R=$(awk -F'\t' '$1=="facebook/prophet"&&$4=="REDIRIGE"{print 1}' "$OUT/controles199_v2.tsv")
N=$(awk -F'\t' '$1=="gmilano/este-repo-no-existe-199"&&$4=="NO_RESUELVE"{print 1}' "$OUT/controles199_v2.tsv")
echo "  CTL+ EXISTE=${P:-FALLA}  CTL~ REDIRIGE=${R:-FALLA}  CTL- NO_RESUELVE=${N:-FALLA}"
[ "${P:-}" = 1 ] && [ "${R:-}" = 1 ] && [ "${N:-}" = 1 ] || { echo "CONTROL REVENTADO -- ABORTA"; exit 1; }
echo; echo "== LOS 18 DE LA POBLACION SELLADA =="
{ echo -e "slug\tls_rc\tsearch\tveredicto"
  python3 -I -c "import json;print('\n'.join(json.load(open('compose/code/p199-redirige/poblacion199.json'))['poblacion']))" \
  | while read -r s; do clasifica "$s"; done; } | tee "$OUT/clasifica199.tsv" | awk -F'\t' '{printf "  %-60s %-6s %-9s %s\n",$1,$2,$3,$4}'
echo; echo "== RECUENTO SOBRE LOS 18 =="
tail -n +2 "$OUT/clasifica199.tsv" | awk -F'\t' '{c[$4]++} END{for(k in c) printf "  %-14s %d\n",k,c[k]}'
echo "FIN"
