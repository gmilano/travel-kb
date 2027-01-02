#!/usr/bin/env bash
# 199-D1: `rc=0` NO es existencia -- un repositorio VACIO devuelve rc=0 y CERO lineas.
# Tercer eje obligatorio: el NUMERO DE REFS.  Control positivo y negativo a mano, misma corrida.
set -u; cd "$(git rev-parse --show-toplevel)"
echo -e "slug\trc\trefs\tsearch\tveredicto_v3"
mide () {
  local s="$1" rc n st v
  GIT_TERMINAL_PROMPT=0 timeout 25 git ls-remote "https://github.com/$s" </dev/null >/tmp/r_$$ 2>/dev/null; rc=$?
  n=$(wc -l </tmp/r_$$); rm -f /tmp/r_$$
  st=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.total_count' 2>&1 | grep -oE 'HTTP 422|^[0-9]+$' | head -1)
  if   [ $rc -ne 0 ];                      then v=NO_RESUELVE
  elif [ "$n" -eq 0 ];                     then v=VACIO
  elif [ "$st" = "HTTP 422" ];             then v=REDIRIGE
  else                                          v=EXISTE; fi
  echo -e "$s\t$rc\t$n\t${st:-?}\t$v"
}
mide valhalla/valhalla                     # CTL+ : EXISTE con refs
mide gmilano/este-repo-no-existe-199       # CTL- : NO_RESUELVE
mide facebook/prophet                      # CTL~ : REDIRIGE
for s in apache/ofbiz-framework odoo/odoo hellosafe/travel-insurance-mcp \
         animadurkar/machine-learning-for-global-wildlife-trafficking \
         gaku1205/hakata-lost-found-auction alibaba-flyai/flyai mapnificent/mapnificent \
         mainmatter/restations desarrollador011/registronacionaldeturismo apache/ofbiz \
         yealexchen/flyai; do mide "$s"; done
echo "FIN"
