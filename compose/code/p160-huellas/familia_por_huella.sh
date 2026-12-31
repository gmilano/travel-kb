#!/usr/bin/env bash
# pasada 160 - cota 160-P1 (b). CERO RED.
# 160-D2: 'owner/repo' y 'dir/file.ext' tienen LA MISMA FORMA (familia 87-D1 / 89-D7 de retail).
# 160-D3: el filtro se aplica AL CAMPO 2, no al registro entero. Aplicado al registro,
#         el tercer campo (siempre un *.md) hacia casar TODAS las filas y borraba 1717 de 1717.
set -u
cd "$(dirname "$0")/../../.." || exit 1
SRC=/tmp/pairs160.tsv
awk -F'\t' '
  BEGIN{ bad="^(main|master|trunk|lib|src|docs|repos|agents|intel|verticals|compose|ingest|search)/" }
  {
    s=$2
    if (s ~ bad)                       { print s > "/tmp/desc160.txt"; next }
    if (s ~ /^v[0-9][0-9.]*\//)        { print s > "/tmp/desc160.txt"; next }
    if (s ~ /\.(md|txt|ts|js|json|py|sh|yml|yaml|html|csv|tsv)$/) { print s > "/tmp/desc160.txt"; next }
    print
  }' "$SRC" > /tmp/pairs160_clean.tsv
echo "pares antes: $(wc -l < $SRC)   despues: $(wc -l < /tmp/pairs160_clean.tsv)"
echo "valores descartados por FORMA (160-D2), impresos para auditoria:"
sort -u /tmp/desc160.txt | sed 's/^/   /'
echo
echo "### huella | n_repos | familia dominante nombrada en las MISMAS filas"
cut -f1,2 /tmp/pairs160_clean.tsv | sort -u | cut -f1 | uniq -c | awk '$1>1{print $1"\t"$2}' \
 | sort -rn > /tmp/multi160.tsv
echo "huellas multi-repo: $(wc -l < /tmp/multi160.tsv)"
while IFS=$'\t' read -r n h; do
  fam=$(grep -h -- "$h" agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
          verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md 2>/dev/null \
        | grep -oE 'Apache-2\.0|BSD-3-Clause|BSD-2-Clause|AGPL-3\.0|LGPL-[0-9.]+|GPL-3\.0|GPL-2\.0|MPL-2\.0|CC0-1\.0|CC-BY-[A-Za-z0-9.-]+|Unlicense|EUPL-[0-9.]+|ISC|MIT' \
        | sort | uniq -c | sort -rn | head -1 | awk '{print $2" x"$1}')
  printf '%-14s %3s  %s\n' "$h" "$n" "${fam:-SIN-FAMILIA-EN-FILA}"
done < /tmp/multi160.tsv
