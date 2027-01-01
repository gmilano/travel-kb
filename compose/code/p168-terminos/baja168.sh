#!/usr/bin/env bash
# 168-P4 paso 1 - BAJA los resultados a disco UNA vez (no se re-consulta en cada medicion)
# y lista los co-terminos por NUMERO DE REPOSITORIOS (no por ocurrencias de token: contar
# ocurrencias inflo 'agencia(159)' sobre 100 resultados y no es una tasa).
D="$(dirname "$0")/crudo"
for termo in "$@"; do
  f="$D/$(echo "$termo" | tr ' ' '_').json"
  if [ ! -s "$f" ]; then
    gh api -X GET search/repositories -f q="$termo in:name,description" -f per_page=100 > "$f" 2>/dev/null
  fi
  tc=$(jq -r 'if type=="object" and has("total_count") then .total_count else "NOFORMA" end' "$f")
  n=$(jq -r '(.items//[])|length' "$f")
  echo "### $termo  (total_count=$tc, bajados=$n)"
  # co-terminos por NUMERO DE REPOS: un token cuenta una vez por repo
  jq -r '(.items//[])[]|((.name//"")+" "+(.description//""))' "$f" \
    | tr 'A-Z' 'a-z' | sed 's/[^a-z0-9áéíóúàâçèêëîïôùûüñãõ]/ /g' \
    | awk '{delete v; for(i=1;i<=NF;i++){if(length($i)>=4 && !($i in v)){v[$i]=1; print $i}}}' \
    | sort | uniq -c | sort -rn | head -12 | awk '{printf "%s(%s) ", $2, $1}'
  echo; echo
done
