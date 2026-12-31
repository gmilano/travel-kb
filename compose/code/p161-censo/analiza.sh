#!/usr/bin/env bash
# p161-censo/analiza.sh — lee censo161.tsv y responde `161-P2` y `161-P6`.
# Uso: analiza.sh <censo.tsv> <raiz-de-la-kb>
set -uo pipefail
T="$1"; KB="${2:-.}"; HOY=$(date +%s)
echo "===== DENOMINADOR ====="
printf 'slugs pedidos (fila de tabla) : %s\n' "$(wc -l < "$T.in")"
printf 'resueltos por search/repos    : %s\n' "$(wc -l < "$T")"
printf 'NO resueltos                  : %s\n' "$(wc -l < "$T.missing")"
printf 'en error de API (NO es ausencia): %s\n' "$(wc -l < "$T.apierror")"
echo
echo "===== 161-P2: ARCHIVADOS ====="
ARCH=$(awk -F'\t' '$2=="true"{print $1}' "$T")
printf 'archivados: %s de %s resueltos\n' "$(printf '%s\n' "$ARCH" | grep -c . )" "$(wc -l < "$T")"
echo "--- los archivados, y si están EN FILA DE TABLA de un entregable ---"
printf '%s\n' "$ARCH" | grep . | while read -r s; do
  # ¿aparece en una línea que empieza por | en alguno de los 8 entregables?
  n=$(grep -lE "^\|.*github\.com/$s([^A-Za-z0-9_.-]|$)" \
      "$KB"/agents/top.md "$KB"/agents/trending.md "$KB"/repos/foundations.md "$KB"/repos/trending.md \
      "$KB"/verticals/solutions.md "$KB"/intel/market.md "$KB"/intel/trends.md "$KB"/compose/patterns.md 2>/dev/null | wc -l)
  st=$(awk -F'\t' -v S="$s" '$1==S{print $3"\t"$4}' "$T")
  printf '  %-50s %s  en_fila_de_tabla=%s\n' "$s" "$st" "$n"
done
echo
echo "===== 161-P6: OBSOLESCENCIA (pushed_at) ====="
awk -F'\t' -v HOY="$HOY" '
  NF>=4 {
    cmd="date -d \"" $4 "\" +%s 2>/dev/null"; cmd | getline t; close(cmd)
    if (t>0) { m=int((HOY-t)/2629800); print m"\t"$1"\t"$3"\t"$4 }
  }' "$T" | sort -rn > "$T.edad"
TOT=$(wc -l < "$T.edad")
V12=$(awk -F'\t' '$1>12' "$T.edad" | wc -l)
V24=$(awk -F'\t' '$1>24' "$T.edad" | wc -l)
printf 'con pushed_at legible : %s\n' "$TOT"
printf 'parados > 12 meses    : %s (%.1f %%)\n' "$V12" "$(awk -v a="$V12" -v b="$TOT" 'BEGIN{print (b?100*a/b:0)}')"
printf 'parados > 24 meses    : %s (%.1f %%)\n' "$V24" "$(awk -v a="$V24" -v b="$TOT" 'BEGIN{print (b?100*a/b:0)}')"
printf 'máximo (meses)        : %s\n' "$(head -1 "$T.edad" | cut -f1)"
echo "--- los 12 más parados ---"
head -12 "$T.edad" | awk -F'\t' '{printf "  %3s meses  %-48s %6s*  %s\n",$1,$2,$3,$4}'
echo
echo "===== LICENCIA SEGÚN LA API (aserción de tercero, NO es la concesión) ====="
awk -F'\t' '{print $5}' "$T" | sort | uniq -c | sort -rn | head -12
