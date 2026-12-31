#!/usr/bin/env bash
# 152-P5 (segunda version). La PRIMERA conto como INDEXADO cada error 422 de la API,
# porque `gh api --jq` imprime el JSON de error por STDOUT y `[ -n "$api" ]` lo da por bueno
# (152-D3; es `89-D8` de retail otra vez). Ahora el valor se VALIDA CON FORMA de slug.
# Los TRES casos conocidos van DENTRO de la misma corrida como CONTROL.
cd "$(dirname "$0")/../../.." || exit 1
D=compose/code/p152-fecha
{ echo "CTRL pydevcasts/travelai"; echo "CTRL ipeaGIT/flightsbr"; echo "CTRL beans69584/around-nippon"; } > $D/pob152b.txt
sed 's/^/POB /' $D/pob152.txt >> $D/pob152b.txt
: > $D/dos_canales152b.tsv
while read -r tag s; do
  raw=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.items[0].full_name' 2>&1 | head -1)
  # SOLO es un slug si tiene forma de slug. Un JSON de error NO la tiene.
  if printf '%s' "$raw" | grep -qE '^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$'; then
     api="$raw"
  else
     api="422"
  fi
  if [ "$api" != "422" ]; then
     printf '%s\t%s\tINDEXADO\t%s\t-\t-\n' "$tag" "$s" "$api" >> $D/dos_canales152b.tsv
  else
     m=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$s/main/README.md")
     r=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$s/master/README.md")
     if [ "$m" = "200" ] || [ "$r" = "200" ]; then cls=MOVIDO; else cls=NO_ESTA; fi
     printf '%s\t%s\t%s\t-\t%s\t%s\n' "$tag" "$s" "$cls" "$m" "$r" >> $D/dos_canales152b.tsv
  fi
  sleep 2
done < $D/pob152b.txt
echo FIN
