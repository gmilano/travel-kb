#!/usr/bin/env bash
# pasada 175 -- 175-P3, TERCERA version y la unica que responde la pregunta.
#  v1: grafia "serie de ruido #N"        -> 161 ids, 142 "huecos"  (FALSO)
#  v2: + "Ruido #N" y extremos de rango  -> 204 ids, 113 "huecos"  (FALSO)
#  v3: + EXPANDE los rangos de "Censo de ruido #A-#B" (un id por consulta)
# La 158 dejo escrito que hay TRES grafias; lo que ninguna pasada dijo es que hay
# DOS UNIDADES: un id suelto y un RANGO. Contar etiquetas no mide ocupacion.
set -u
cd "$(dirname "$0")/../../.." || exit 1
FICHEROS="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
for f in $FICHEROS; do
  grep -inE '(serie|censo)? ?de ?ruido[^0-9#]{0,8}#[0-9]+|ruido[^0-9#]{0,8}#[0-9]+' "$f" 2>/dev/null \
  | while IFS=: read -r ln rest; do
      # rango A-B o A–B  => expandir [A..B]
      echo "$rest" | grep -oE '#[0-9]+(–|-)#?[0-9]+' | while read -r r; do
        a=$(echo "$r" | grep -oE '^#[0-9]+' | tr -d '#')
        b=$(echo "$r" | grep -oE '[0-9]+$')
        if [ -n "$a" ] && [ -n "$b" ] && [ "$b" -ge "$a" ] && [ $((b-a)) -le 60 ]; then
          for i in $(seq "$a" "$b"); do printf '%s\t%s\t%s\trango\n' "$i" "$f" "$ln"; done
        fi
      done
      # ids sueltos
      echo "$rest" | grep -oiE 'ruido[^0-9#]{0,8}#[0-9]+' | grep -oE '[0-9]+$' | while read -r id; do
        printf '%s\t%s\t%s\tsuelto\n' "$id" "$f" "$ln"
      done
    done
done | sort -n -k1,1
