#!/bin/bash
# pasada 190 -- EXTENSION DECLARADA, FUERA de la cota sellada 190-P6.
# glibc probo que existe una 5.a grafia: COPYING.LIB. La cota sello 4; esto se mide aparte
# y NO se puntua (187-D1: para cambiar una variable se EDITA el instrumento, y queda constancia).
printf 'slug\tgrafia\tbytes\n' > extension190.tsv
n=0
while read -r s; do
  [ -z "$s" ] && continue
  for g in COPYING.LIB COPYING.lesser copying COPYING.GPL; do
    c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 12 "https://raw.githubusercontent.com/$s/HEAD/$g")
    if [ "$c" = "200" ]; then
      b=$(curl -s --max-time 15 "https://raw.githubusercontent.com/$s/HEAD/$g" | wc -c)
      printf '%s\t%s\t%s\n' "$s" "$g" "$b" >> extension190.tsv; n=$((n+1)); break
    fi
  done
done < muestra190.txt
echo "CTRL+ bminor/glibc COPYING.LIB = $(curl -s -o /dev/null -w '%{http_code}' --max-time 12 https://raw.githubusercontent.com/bminor/glibc/HEAD/COPYING.LIB)"
echo "CTRL- nonexistent-owner-zzz/nope-zzz COPYING.LIB = $(curl -s -o /dev/null -w '%{http_code}' --max-time 12 https://raw.githubusercontent.com/nonexistent-owner-zzz/nope-zzz/HEAD/COPYING.LIB)"
echo "hallazgos en la extension: $n"
