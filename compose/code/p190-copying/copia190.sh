#!/bin/bash
# pasada 190 -- 190-P6: COPYING* como grafia de primer nivel (nominacion 4 de la 189).
# 4 grafias sobre HEAD. 189-D1: control POSITIVO y NEGATIVO en la MISMA corrida.
# 187-D3: la sonda que alimenta el recuento se REPITE. 188-D4: el ERROR != la senyal.
G="COPYING COPYING.txt COPYING.md COPYING.LESSER"
sonda() {
  local s=$1 g=$2 c
  for k in 1 2; do
    c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 12 "https://raw.githubusercontent.com/$s/HEAD/$g")
    [ "$c" = "200" ] && { echo 200; return; }
    [ "$c" = "404" ] && { echo 404; return; }
    sleep 2
  done
  echo "$c"
}
printf 'slug\tgrafia_hallada\tbytes\tfamilia_en_el_cuerpo\n' > copia190.tsv
while read -r s; do
  [ -z "$s" ] && continue
  hit=""
  for g in $G; do
    if [ "$(sonda "$s" "$g")" = "200" ]; then
      txt=$(curl -s --max-time 15 "https://raw.githubusercontent.com/$s/HEAD/$g")
      n=$(printf '%s' "$txt" | wc -c)
      fam=$(printf '%s' "$txt" | grep -oiE 'GNU LESSER GENERAL PUBLIC LICENSE|GNU AFFERO GENERAL PUBLIC LICENSE|GNU GENERAL PUBLIC LICENSE|MIT License|Apache License[, ]*Version 2\.0|Mozilla Public License|Eclipse Public License|Permission is hereby granted, free of charge|Redistribution and use in source and binary forms|CC0 1\.0|Creative Commons|European Union Public Licence|DO WHAT THE FUCK YOU WANT' | head -1)
      printf '%s\t%s\t%s\t%s\n' "$s" "$g" "$n" "${fam:-SIN-FAMILIA}" >> copia190.tsv
      hit=1; break
    fi
  done
  [ -z "$hit" ] && printf '%s\tNINGUNA(4)\t0\t-\n' "$s" >> copia190.tsv
done < muestra190.txt
echo "--- controles en la MISMA corrida (189-D1) ---"
echo "CTRL+ journeyapps/zxing-android-embedded COPYING@HEAD = $(sonda journeyapps/zxing-android-embedded COPYING)  (la 189 lo hallo por COPYING)"
echo "CTRL+ bminor/glibc COPYING@HEAD                      = $(sonda bminor/glibc COPYING)"
echo "CTRL- nonexistent-owner-zzz/nope-zzz COPYING@HEAD     = $(sonda nonexistent-owner-zzz/nope-zzz COPYING)"
echo "FIN: $(( $(wc -l < copia190.tsv) - 1 )) slugs sondeados"
