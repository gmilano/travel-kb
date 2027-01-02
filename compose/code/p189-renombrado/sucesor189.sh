#!/bin/bash
# pasada 189 -- para cada disparo que PERSISTE, buscar el sucesor y probarlo por
# IDENTIDAD DE HEAD (`Receta P187-2`). `Patrón 475`: HEAD igual no distingue alias
# de fork-sin-divergir; lo que se publica es la identidad, no la causa.
printf 'slug_censo\thead_censo\tcandidato\thead_candidato\tidentidad\n' > sucesor189.tsv
awk -F'\t' 'NR>1 && $5=="PERSISTE"{print $1}' reprueba189.tsv | while read -r s; do
  hc=$(timeout 30 git ls-remote "https://github.com/$s" HEAD 2>/dev/null | awk '{print substr($1,1,12)}')
  repo=${s#*/}
  cand=$(gh api -X GET search/repositories -f q="$repo in:name" --jq '.items[]?.full_name' 2>/dev/null | grep -iv "^$s$" | head -4)
  if [ -z "$cand" ]; then printf '%s\t%s\t-\t-\tSIN-CANDIDATO\n' "$s" "${hc:-SIN}" >> sucesor189.tsv; fi
  for c in $cand; do
    hk=$(timeout 30 git ls-remote "https://github.com/$c" HEAD 2>/dev/null | awk '{print substr($1,1,12)}')
    id=DISTINTO; [ -n "$hc" ] && [ "$hc" = "$hk" ] && id=MISMO-HEAD
    printf '%s\t%s\t%s\t%s\t%s\n' "$s" "${hc:-SIN}" "$c" "${hk:-SIN}" "$id" >> sucesor189.tsv
  done
  sleep 3
done
echo "FIN"
