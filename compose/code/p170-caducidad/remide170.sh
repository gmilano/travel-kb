#!/usr/bin/env bash
# 170-P3: months-since-push can only GROW. If today's value is SMALLER than the
# claim's N, a push landed after the claim was written => the claim EXPIRED.
set -u
HOY=$(date +%s)
printf 'slug\tafirmado\tpushed_at\tmeses_hoy\tveredicto\n'
while IFS=$'\t' read -r f n slug q; do
  [ -z "${slug:-}" ] && continue
  num=$(printf '%s' "$q" | grep -oE '^[0-9]+')
  unit=$(printf '%s' "$q" | grep -oE 'meses|años')
  [ "$unit" = "años" ] && num=$((num*12))
  j=$(gh api -X GET search/repositories -f q="repo:$slug" 2>/dev/null)
  p=$(printf '%s' "$j" | jq -r 'if type=="object" and has("items") and (.items|length)>0 then .items[0].pushed_at else "SIN_FILA" end' 2>/dev/null)
  if [ "$p" = "SIN_FILA" ] || [ -z "$p" ] || [ "$p" = "null" ]; then
    printf '%s\t%s\t%s\t-\tNO_MEDIBLE\n' "$slug" "$q" "${p:-ERROR}"; sleep 2; continue
  fi
  ps=$(date -d "$p" +%s 2>/dev/null) || { printf '%s\t%s\t%s\t-\tFECHA_ILEGIBLE\n' "$slug" "$q" "$p"; sleep 2; continue; }
  meses=$(( (HOY - ps) / 2629746 ))
  if [ "$meses" -lt "$num" ]; then v="🔴 CADUCADA"; else v="vigente"; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$q" "$p" "$meses" "$v"
  sleep 2
done < afirmaciones.tsv
