#!/usr/bin/env bash
set -uo pipefail
SPELLINGS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.md LICENSE-MIT license license.md"
FAM='MIT|Apache|BSD|GPL|AGPL|LGPL|MPL|CC0|CC-BY|ODbL|EUPL|Unlicense|ISC|BSL|Elastic|Proprietary'
one(){ slug="$1"; tmp=$(mktemp)
  for br in main master; do for sp in $SPELLINGS; do
    code=$(curl -s -o "$tmp" -w '%{http_code}' --max-time 20 "https://raw.githubusercontent.com/$slug/$br/$sp")
    if [ "$code" = "200" ]; then b=$(wc -c <"$tmp"|tr -d ' ')
      if [ "$b" -ge 200 ]; then f=$(grep -oiE "$FAM" "$tmp"|head -1)
        printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "${f:-NO_FAMILY}" "$sp" "$b"; rm -f "$tmp"; return
      fi; fi
  done; done
  printf '%s\t-\tNONE\t-\t0\n' "$slug"; rm -f "$tmp"; }
export -f one; export SPELLINGS FAM
xargs -P 10 -I{} bash -c 'one {}' < es30.txt > concesion_es148.tsv
sort -o concesion_es148.tsv concesion_es148.tsv
