#!/usr/bin/env bash
# 164: DOBLE IDENTIDAD — un repositorio contado como DOS entidades porque el catalogo
# guarda su nombre VIEJO y su nombre NUEVO. Cero red.
set -uo pipefail
CEN=../p163-censo/censo163.tsv
: > duplicados164.tsv
# fuente\tdestino de las tres tandas
{ awk -F'\t' '$1=="RENOMBRE_PROBADO"{print $2"\t"$3}' ../p163-nocanon/canon163.tsv
  awk -F'\t' '$2=="RENOMBRE_PROBADO"{print $1"\t"$3}' hash164.tsv
  awk -F'\t' '$2=="RENOMBRE_PROBADO"{print $1"\t"$3}' resto164.tsv
} | sort -u > pares27.tsv
amb=0; tot=0
while IFS=$'\t' read -r vie nue; do
  [ -z "$vie" ] && continue
  tot=$((tot+1))
  v=$(grep -cE "^${vie}	" "$CEN" 2>/dev/null || true); v=${v:-0}
  n=$(grep -cE "^${nue}	" "$CEN" 2>/dev/null || true); n=${n:-0}
  if [ "$v" -gt 0 ] && [ "$n" -gt 0 ]; then st=DOBLE_IDENTIDAD; amb=$((amb+1))
  elif [ "$n" -gt 0 ]; then st=SOLO_NUEVO
  elif [ "$v" -gt 0 ]; then st=SOLO_VIEJO
  else st=NINGUNO_EN_CENSO; fi
  printf '%s\t%s\t%s\tviejo=%s\tnuevo=%s\n' "$st" "$vie" "$nue" "$v" "$n" >> duplicados164.tsv
done < pares27.tsv
sort duplicados164.tsv -o duplicados164.tsv
printf 'pares de renombre probados = %s\n  DOBLE IDENTIDAD en el censo = %s\n' "$tot" "$amb"
