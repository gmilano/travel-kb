#!/usr/bin/env bash
# Open each CADUCADA: is it a real expiry, or my comparator rounding?
# Prose rounds UP ("5 anos" for 4y11m); integer floor division then reads as expired.
set -u
HOY=$(date -d 2027-01-01 +%s)
while IFS=$'\t' read -r slug afirmado push meses v; do
  case "$v" in *CADUCADA*) ;; *) continue;; esac
  num=$(printf '%s' "$afirmado" | grep -oE '^[0-9]+'); unit=$(printf '%s' "$afirmado" | grep -oE 'meses|años')
  [ "$unit" = "años" ] && num=$((num*12))
  ps=$(date -d "$push" +%s); dias=$(( (HOY-ps)/86400 ))
  printf '%s\n  afirmado=%s (=%s meses)  push=%s  dias=%s  meses_exactos=%.1f  delta=%s\n' \
    "$slug" "$afirmado" "$num" "$push" "$dias" "$(echo "scale=1; $dias/30.44" | bc)" "$((num-meses))"
done < p3_resultado.tsv
