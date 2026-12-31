#!/usr/bin/env bash
# 148-P1: enumera la poblacion lusofona por `updated` y sonda la concesion EN BYTES.
# Grafias y vocabulario SELLADOS en compose/predictions_pasada148.md. No se amplian aqui.
set -uo pipefail
OUT=${1:-poblacion148.tsv}
: > items148.tsv
for p in 1 2; do
  gh api -X GET search/repositories -f q='roteiro de viagem' -f sort=updated -f order=desc \
    -f per_page=100 -f page=$p \
    --jq '.items[]|[.full_name,.default_branch,(.license.spdx_id//"null"),.stargazers_count,.pushed_at,((.description//"")|gsub("[\t\n\r]";" "))]|@tsv' >> items148.tsv
  sleep 2
done
sort -u -t$'\t' -k1,1 items148.tsv > items148_uniq.tsv
wc -l < items148_uniq.tsv
