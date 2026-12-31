#!/usr/bin/env bash
# Sonda de concesion EN BYTES. Grafias y vocabulario de familia SELLADOS en el sobre de la 148.
set -uo pipefail
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.md LICENSE-MIT license license.md"
FAM='MIT|Apache|BSD|GPL|AGPL|LGPL|MPL|CC0|CC-BY|ODbL|EUPL|Unlicense|ISC|BSL|Elastic|Proprietary'
one() {
  slug="$1"; br="$2"
  tmp=$(mktemp)
  for sp in $SPELLINGS; do
    code=$(curl -s -o "$tmp" -w '%{http_code}' --max-time 25 \
      "https://raw.githubusercontent.com/$slug/$br/$sp" 2>/dev/null)
    if [ "$code" = "200" ]; then
      bytes=$(wc -c < "$tmp" | tr -d ' ')
      if [ "$bytes" -ge 200 ]; then
        fam=$(grep -oiE "$FAM" "$tmp" | head -1)
        if [ -n "$fam" ]; then
          printf '%s\t%s\tGRANT\t%s\t%s\t%s\n' "$slug" "$br" "$sp" "$bytes" "$fam"
          rm -f "$tmp"; return
        else
          printf '%s\t%s\tNO_FAMILY\t%s\t%s\t-\n' "$slug" "$br" "$sp" "$bytes"
          rm -f "$tmp"; return
        fi
      else
        printf '%s\t%s\tTOO_SMALL\t%s\t%s\t-\n' "$slug" "$br" "$sp" "$bytes"
        rm -f "$tmp"; return
      fi
    fi
  done
  printf '%s\t%s\tNONE\t-\t0\t-\n' "$slug" "$br"
  rm -f "$tmp"
}
export -f one; export SPELLINGS FAM
cut -f1,2 items148_uniq.tsv | tr '\t' ' ' | xargs -P 12 -n 2 bash -c 'one "$0" "$1"' > concesion148.tsv
sort -o concesion148.tsv concesion148.tsv
wc -l < concesion148.tsv
