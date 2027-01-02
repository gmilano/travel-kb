#!/usr/bin/env bash
# 199: ¿el `422` que esta KB usa como prueba de NO EXISTE discrimina la existencia?
# Control POSITIVO escrito a mano: repos cuya existencia prueba `ls-remote` rc=0 en la MISMA corrida.
set -u; cd "$(git rev-parse --show-toplevel)"
echo -e "slug\tls_remote_rc\texistencia_probada\tsearch_repo_status\tdiscrimina"
for s in valhalla/valhalla facebook/prophet odoo/odoo apache/ofbiz graphhopper/graphhopper \
         gmilano/este-repo-no-existe-199 zzz-noexiste/control-inventado-199; do
  GIT_TERMINAL_PROMPT=0 timeout 25 git ls-remote "https://github.com/$s" HEAD </dev/null >/dev/null 2>&1; rc=$?
  ex=$([ $rc -eq 0 ] && echo EXISTE || echo NO_EXISTE)
  st=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.total_count' 2>&1 | grep -oE 'HTTP [0-9]+|^[0-9]+$' | head -1)
  echo -e "$s\t$rc\t$ex\t${st:-?}\t-"
done
echo "FIN"
