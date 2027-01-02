#!/usr/bin/env bash
# 197-D4, medida DEFENDIBLE (v3). v1 conto 38/44 y v2 37/32: las dos sobre-marcaron.
# Clase que IMPORTA: la sonda que CAPTURA un hash en una variable para COMPARARLO.
# Condiciones, las cuatro: ejecuta `git ls-remote` + arg HEAD, captura con $( ),
# extrae campo con awk/cut, y NO recorta a la primera linea.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p197-controles/lsremote197c.tsv
printf 'instrumento\tlinea\tguarda\n' > $OUT
tot=0; mal=0
while IFS= read -r hit; do
  f=${hit%%:*}; rest=${hit#*:}; n=${rest%%:*}; line=${rest#*:}
  [ "$f" = "compose/code/p197-controles/lsremote197c.sh" ] && continue     # no auto-contarse
  t=$(printf '%s' "$line" | sed 's/^[[:space:]]*//')
  case "$t" in '#'*) continue;; esac
  printf '%s' "$t" | grep -qE 'git ls-remote[^|]*(HEAD|--symref)'      || continue
  printf '%s' "$t" | grep -qE '\$\('                                   || continue   # captura
  printf '%s' "$t" | grep -qE 'awk|cut'                                || continue   # extrae campo
  tot=$((tot+1))
  if printf '%s' "$t" | grep -qE 'head -1|NR==1'; then g=SI; else g=NO; mal=$((mal+1)); fi
  printf '%s\t%s\t%s\n' "$f" "$n" "$g" >> $OUT
  printf '  %s %-44s %s\n' "$([ $g = SI ] && echo ✅ || echo 🔴)" "$f:$n" "$(printf '%s' "$t" | cut -c1-52)"
done < <(grep -rn 'git ls-remote' compose/code/ --include='*.sh' --include='*.py' 2>/dev/null | sort)
echo
echo "sondas que CAPTURAN un hash para compararlo : $tot"
echo "de esas, SIN recorte a la primera linea     : $mal"
echo "FIN"
