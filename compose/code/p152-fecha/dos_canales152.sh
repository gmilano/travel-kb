#!/usr/bin/env bash
# 152-P5 -- firma de DOS CANALES sobre los primeros 100 slugs de repos/foundations.md.
# renombrado/movido = search 422 + raw 200 ; muerto/privado = search 422 + raw 404.
# raw NO se consulta si search responde: un slug indexado no es ni movido ni muerto.
# curl con %{http_code} y NO -sI  (Patron 305: la 1a linea de -sI es el 200 del proxy).
cd "$(dirname "$0")/../../.." || exit 1
grep -ohE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' repos/foundations.md \
  | sed 's#github.com/##' | sed 's/[).,]*$//' | sort -u | head -100 > compose/code/p152-fecha/pob152.txt
: > compose/code/p152-fecha/dos_canales152.tsv
while read -r s; do
  api=$(gh api -X GET search/repositories -f q="repo:$s" --jq '.items[0].full_name' 2>/dev/null | head -1)
  if [ -n "$api" ] && [ "$api" != "null" ]; then
     printf '%s\tINDEXADO\t%s\t-\t-\n' "$s" "$api" >> compose/code/p152-fecha/dos_canales152.tsv
  else
     m=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$s/main/README.md")
     r=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$s/master/README.md")
     if [ "$m" = "200" ] || [ "$r" = "200" ]; then cls=MOVIDO; else cls=NO_ESTA; fi
     printf '%s\t%s\t-\t%s\t%s\n' "$s" "$cls" "$m" "$r" >> compose/code/p152-fecha/dos_canales152.tsv
  fi
  sleep 2
done < compose/code/p152-fecha/pob152.txt
echo "FIN"
