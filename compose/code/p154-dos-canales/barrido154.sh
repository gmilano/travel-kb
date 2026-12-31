#!/bin/bash
# 154-P1(b): las 19 ausencias SIN_SPDX, barridas con las 18 grafias de Patron 343 enmendado
# + canal del badge del README + directorio LICENSES/ de REUSE (Patron 331).
# Salida: TSV. CERO suposiciones: todo codigo HTTP se escribe.
RAW=https://raw.githubusercontent.com
G18="LICENSE LICENSE.md LICENSE.txt LICENSE.TXT LICENCE LICENCE.md COPYING COPYING.txt License License.md License.txt license license.md license.txt licence.txt LICENSE-MIT MIT-LICENSE Licence"
IN="${1:-ausencias19.tsv}"
OUT="${2:-barrido154.tsv}"
: > "$OUT"
n=0
while IFS=$'\t' read -r slug rama; do
  [ -z "$slug" ] && continue
  n=$((n+1))
  hit=""; hit_g=""; sz=0
  for g in $G18; do
    code=$(curl -s -o /tmp/b154.body -w '%{http_code}' "$RAW/$slug/$rama/$g")
    if [ "$code" = "200" ]; then
      sz=$(wc -c < /tmp/b154.body)
      # un fichero de 0 bytes no es una concesion
      if [ "$sz" -gt 0 ]; then hit="$g"; hit_g="$g"; cp /tmp/b154.body "cuerpos154/${slug//\//_}__${rama}__${g}" 2>/dev/null; break; fi
    fi
  done
  # canal README badge
  rcode=$(curl -s -o /tmp/r154.body -w '%{http_code}' "$RAW/$slug/$rama/README.md")
  badge="-"
  if [ "$rcode" = "200" ]; then
    badge=$(grep -oiE '(license|licence)[^)]{0,40}(mit|apache|bsd|gpl|mpl|agpl|lgpl|cc-by|proprietary|unlicense)[^)]{0,12}' /tmp/r154.body | head -1 | tr '\t' ' ')
    [ -z "$badge" ] && badge="SIN_BADGE"
  else
    badge="README_$rcode"
  fi
  # canal LICENSES/ de REUSE (grafias SPDX mas comunes)
  reuse="-"
  for sp in MIT.txt Apache-2.0.txt BSD-3-Clause.txt GPL-3.0-or-later.txt CC-BY-4.0.txt EUPL-1.2.txt; do
    c2=$(curl -s -o /dev/null -w '%{http_code}' "$RAW/$slug/$rama/LICENSES/$sp")
    [ "$c2" = "200" ] && { reuse="LICENSES/$sp"; break; }
  done
  [ -z "$hit" ] && hit="AUSENTE_EN_18"
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$hit" "$sz" "$badge" "$reuse" >> "$OUT"
  echo "[$n] $slug ($rama) -> $hit ${sz}B | badge=$badge | reuse=$reuse"
done < "$IN"
