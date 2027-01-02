#!/bin/bash
# pasada 190 -- 190-P4: el canal MANDADO global, 5.a pasada con la misma metrica.
#  (i) pertenencia al censo, INSENSIBLE A CAJA (188-D5 / Patron 476)
#  (ii) existe (raw 200 sobre HEAD) -- 188-D4: el ERROR del canal se distingue de la senyal
#  (iii) control POSITIVO y NEGATIVO en la MISMA corrida (189-D1)
# 189-D2 / Patron 479: la poblacion se reproduce con SU comando; KB se pasa como argumento.
KB=${KB:-/home/user/travel-kb}
OUT=censo_A190.tsv
printf 'slug\ten_censo_i\traw_head\tveredicto\n' > $OUT
mide() {
  local s=$1
  local c t r
  c=$(grep -ril "^$s$" "$KB/compose/code/p171-descubre/censo_total.txt" 2>/dev/null | wc -l)
  t=$(grep -ril -- "$s" "$KB"/agents/*.md "$KB"/repos/*.md "$KB"/verticals/*.md "$KB"/intel/*.md "$KB"/compose/patterns.md 2>/dev/null | wc -l)
  for k in 1 2 3; do
    r=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "https://raw.githubusercontent.com/$s/HEAD/README.md")
    [ "$r" = "200" ] && break
    sleep 2
  done
  echo "$((c+t))|$r"
}
while read -r s; do
  [ -z "$s" ] && continue
  IFS='|' read -r n r <<< "$(mide "$s")"
  if [ "$n" -gt 0 ]; then v=EN-CENSO; elif [ "$r" = "200" ]; then v=NUEVO; else v=NO-RESUELVE; fi
  printf '%s\t%s\t%s\t%s\n' "$s" "$n" "$r" "$v" >> $OUT
done < candidatos_A190.txt
# --- CONTROLES en la MISMA corrida (189-D1) ---
echo "--- controles ---"
IFS='|' read -r n r <<< "$(mide Qloapps/QloApps)";                 echo "CTRL+ Qloapps/QloApps        censo=$n raw=$r  (espera censo>0, raw 200)"
IFS='|' read -r n r <<< "$(mide nonexistent-owner-zzz/nope-zzz)";  echo "CTRL- nonexistent/nope       censo=$n raw=$r  (espera censo=0, raw 404)"
echo "FIN: $(( $(wc -l < $OUT) - 1 )) candidatos"
