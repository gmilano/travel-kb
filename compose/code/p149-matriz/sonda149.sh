#!/usr/bin/env bash
# 149-P1: lee los BYTES de la concesion. fam_of() es la de lector_v2_148.sh SIN CAMBIAR EL VOCABULARIO.
set -uo pipefail
fam_of() {
  f="$1"; t=$(head -4 "$f")
  if grep -qiF 'Affero General Public License' <<<"$t"; then echo "AGPL"; return; fi
  if grep -qiF 'Lesser General Public License' <<<"$t"; then echo "LGPL"; return; fi
  if grep -qiF 'General Public License' <<<"$t"; then
    grep -qF 'Version 3' <<<"$t" && { echo "GPL-3.0"; return; }
    grep -qF 'Version 2' <<<"$t" && { echo "GPL-2.0"; return; }
    echo "GPL"; return
  fi
  for n in 'PolyForm Noncommercial' 'PolyForm' 'Business Source License' 'Elastic License' \
           'Sustainable Use License' 'Server Side Public License' 'Creative Commons' \
           'Open Database License' 'European Union Public Licence' 'Mozilla Public License' \
           'Apache License' 'BSD 3-Clause' 'BSD 2-Clause' 'MIT License' 'The Unlicense' \
           'ISC License' 'Open Software License' 'Academic Free License'; do
    grep -qiF -- "$n" "$f" && { echo "$n"; return; }
  done
  for a in CC0 CC-BY ODbL EUPL AGPL LGPL GPL MPL BSD ISC MIT BSL; do
    grep -qwF -- "$a" "$f" && { echo "$a (abrev)"; return; }
  done
  for p in 'No permission is granted' 'not granted' 'All rights reserved' \
           'Todos os direitos reservados' 'Todos los derechos reservados' \
           'Nao e concedida permissao' 'No se concede permiso'; do
    grep -qiF -- "$p" "$f" && { echo "SIN-CONCESION (reservados)"; return; }
  done
  echo "SIN_FAMILIA"
}
probe() {
  slug="$1"
  for br in main master; do
    for sp in LICENSE LICENSE.md LICENSE.txt; do
      tmp=$(mktemp)
      c=$(curl -s -o "$tmp" -w '%{http_code}' --max-time 20 "https://raw.githubusercontent.com/$slug/$br/$sp")
      if [ "$c" = "200" ] && [ "$(wc -c <"$tmp"|tr -d ' ')" -ge 200 ]; then
        printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$sp" "$(wc -c <"$tmp"|tr -d ' ')" "$(fam_of "$tmp")"
        rm -f "$tmp"; return
      fi; rm -f "$tmp"
    done
  done
  printf '%s\t-\t-\t0\tNINGUNA\n' "$slug"
}
export -f fam_of probe
cut -f1 "$1" | xargs -P 10 -n 1 bash -c 'probe "$0"' > "$2"
sort -o "$2" "$2"
wc -l < "$2"
