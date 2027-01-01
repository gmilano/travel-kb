#!/bin/bash
# pasada 180 -- 180-P1. Re-medir en AMBOS locales todo termino acentuado que esta KB cuenta.
# Patron 427: en locale C, `grep -i` NO pliega vocales acentuadas en MAYUSCULA.
# Control obligatorio sellado: `sin concesion` debe dar C < C.UTF-8 antes de leer nada nuevo.
cd "$(dirname "$0")/../../.." || exit 1
F="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
OUT=compose/code/p180-acentos/remide180.tsv
printf 'termino\tn_locale_C\tn_C_UTF8\tdelta\tpublicado_n_C\tpublicado_n_UTF8\n' > "$OUT"
while IFS= read -r t; do
  [ -z "$t" ] && continue
  nc=$(LC_ALL=C      grep -ohi -- "$t" $F 2>/dev/null | wc -l)
  nu=$(LC_ALL=C.UTF-8 grep -ohi -- "$t" $F 2>/dev/null | wc -l)
  d=$((nu-nc))
  # ¿La KB publica el numero SESGADO (n_C) como cifra en negrita? ¿y el correcto?
  pc=$(LC_ALL=C.UTF-8 grep -ohE "\*\*$(printf '%s' "$nc" | sed 's/[0-9]\{1,\}/&/')\*\*" $F 2>/dev/null | wc -l)
  pu=$(LC_ALL=C.UTF-8 grep -ohE "\*\*$nu\*\*" $F 2>/dev/null | wc -l)
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$t" "$nc" "$nu" "$d" "$pc" "$pu" >> "$OUT"
done < compose/code/p180-acentos/terminos180.txt
cat "$OUT" | awk -F"\t" '{printf "%-18s %8s %8s %7s %8s %8s\n",$1,$2,$3,$4,$5,$6}'
