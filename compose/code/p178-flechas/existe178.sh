#!/usr/bin/env bash
# pasada 178 -- 178-P4. Filtro de EXISTENCIA de los DOS extremos sobre los pares unicos
# de DEF B. Canal: git ls-remote (independiente del indice de busqueda, que da 422 en
# renombres). NO se filtra por forma: 87-D1 / 89-D7 / 176-P3.
set -u
cd "$(dirname "$0")" || exit 1
OUT=existencia178.tsv
printf 'izq\tder\tizq_existe\tder_existe\tlectura\n' > "$OUT"
while IFS=$'\t' read -r A B; do
  [ -z "${B:-}" ] && continue
  if timeout 25 git ls-remote "https://github.com/$A" HEAD >/dev/null 2>&1; then ea=SI; else ea=NO; fi
  if timeout 25 git ls-remote "https://github.com/$B" HEAD >/dev/null 2>&1; then eb=SI; else eb=NO; fi
  if   [ "$ea" = SI ] && [ "$eb" = SI ]; then l="PAR_REAL_repo-repo"
  elif [ "$ea" = SI ] && [ "$eb" = NO ]; then l="NO_ES_PAR(derecha no existe)"
  elif [ "$ea" = NO ] && [ "$eb" = SI ]; then l="NO_ES_PAR(izquierda no existe)"
  else l="NINGUNO_EXISTE"; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$A" "$B" "$ea" "$eb" "$l" >> "$OUT"
done < pares_unicos178.tsv
echo "FIN: $(( $(wc -l < "$OUT") - 1 )) pares evaluados"
echo "--- recuento por lectura ---"
tail -n +2 "$OUT" | cut -f5 | sort | uniq -c | sort -rn
