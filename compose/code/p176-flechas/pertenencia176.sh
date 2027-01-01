#!/usr/bin/env bash
# pasada 176 -- 176-P3. La pregunta NO es "¿este par es un renombre?" sino
# "¿el lado derecho es siquiera un REPOSITORIO?". Canal: git ls-remote (independiente
# del indice de busqueda y de su limite de tasa). Forma != pertenencia (familia 87-D1/89-D7).
set -u
cd "$(dirname "$0")" || exit 1
printf 'izq\tder\tizq_existe\tder_existe\tlectura\n'
while IFS=$'\t' read -r A B; do
  [ -z "${A:-}" ] && continue
  if git ls-remote "https://github.com/$A" HEAD >/dev/null 2>&1; then ea=SI; else ea=NO; fi
  if git ls-remote "https://github.com/$B" HEAD >/dev/null 2>&1; then eb=SI; else eb=NO; fi
  if   [ "$ea" = SI ] && [ "$eb" = SI ]; then l="PAR_REAL_repo-repo"
  elif [ "$ea" = SI ] && [ "$eb" = NO ]; then l="NO_ES_PAR(derecha no es repositorio)"
  elif [ "$ea" = NO ] && [ "$eb" = SI ]; then l="NO_ES_PAR(izquierda no es repositorio)"
  else l="NINGUNO_ES_REPOSITORIO"; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$A" "$B" "$ea" "$eb" "$l"
done < restantes12.tsv
