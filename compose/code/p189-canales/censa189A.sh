#!/bin/bash
# pasada 189 -- 189-P6: el canal MANDADO (4 consultas globales). MISMA metrica que 186/187/188.
#  (i) no esta en el censo  -- 188-D5 / Patron 476: la comprobacion va con -i
#  (ii) existe              -- git ls-remote con HEAD
#  (iii) no es alias por identidad de HEAD de un miembro del censo
# 187-D3: toda sonda de red que alimente un recuento se REPITE (3 intentos).
KB=/tmp/travel-kb
printf 'slug\ten_censo_i\traw\thead\texiste\n' > censo_A189.tsv
while read -r s; do
  [ -z "$s" ] && continue
  # (i) pertenencia al censo, INSENSIBLE A CAJA, sobre censo + ficheros de contenido
  c=$(grep -ril "^$s$" "$KB/compose/code/p171-descubre/censo_total.txt" 2>/dev/null | wc -l)
  t=$(grep -ril -- "$s" "$KB"/agents/*.md "$KB"/repos/*.md "$KB"/verticals/*.md 2>/dev/null | wc -l)
  r=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "https://raw.githubusercontent.com/$s/HEAD/README.md")
  h=""
  for k in 1 2 3; do
    h=$(timeout 25 git ls-remote "https://github.com/$s" HEAD 2>/dev/null | awk 'NR==1{print substr($1,1,12)}')
    [ -n "$h" ] && break
    sleep 3
  done
  if [ -n "$h" ]; then e=SI; else e=NO; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$s" "$((c+t))" "$r" "${h:-SIN-HEAD}" "$e" >> censo_A189.tsv
done < candidatos_A189.txt
echo "FIN: $(( $(wc -l < censo_A189.tsv) - 1 )) candidatos"
