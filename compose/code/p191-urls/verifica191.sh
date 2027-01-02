#!/bin/bash
# pasada 191 -- verificacion de TODA URL publicada en esta pasada.
# 191-D2: `curl -sI` aqui devuelve 200 para un 404 (linea CONNECT del proxy) =>
# NO se usa. Canal: `git ls-remote`, con control positivo y negativo en la misma
# corrida (189-D1). 191-D4: `</dev/null` en todo comando de red dentro del bucle.
cd "$(git rev-parse --show-toplevel)" || exit 1
IN=compose/code/p191-urls/urls191.txt
OUT=compose/code/p191-urls/verif191.tsv
h(){ timeout 25 git ls-remote "https://github.com/$1" HEAD 2>/dev/null </dev/null | head -1 | awk '{print substr($1,1,8)}'; }
{ echo "== CONTROLES =="
  echo "  ctrl+ graphhopper/graphhopper -> '$(h graphhopper/graphhopper)'"
  echo "  ctrl- nonexistent-owner-zzz/nonexistent-repo-zzz -> '$(h nonexistent-owner-zzz/nonexistent-repo-zzz)'"
} 1>&2
printf 'slug\thead\tveredicto\n' > "$OUT"
n=0
while IFS= read -r s || [ -n "$s" ]; do
  [ -z "$s" ] && continue
  n=$((n+1))
  r=$(h "$s")
  if [ -n "$r" ]; then v=VIVO; else v=NO-RESUELVE; r=VACIO; fi
  printf '%s\t%s\t%s\n' "$s" "$r" "$v" >> "$OUT"
done < "$IN"
echo "leidos=$n  filas_escritas=$(( $(wc -l < "$OUT") - 1 ))" 1>&2
