#!/usr/bin/env bash
# pasada 177 -- 177-P6. Reconstruir el extractor de flechas filtrando por EXISTENCIA
# de los DOS extremos, NO por forma. Canal: git ls-remote (independiente del indice).
# 87-D1 / 89-D7 / 176-P3: `owner/repo` y `dir/fichero.ext` son la MISMA FORMA.
set -u
cd "$(dirname "$0")" || exit 1
OUT=existencia177.tsv
printf 'origen\tizq\tder\tizq_existe\tder_existe\tlectura\n' > "$OUT"
while IFS=$'\t' read -r ORIG PAR; do
  [ -z "${PAR:-}" ] && continue
  A=$(printf '%s' "$PAR" | sed 's/ *→.*//')
  B=$(printf '%s' "$PAR" | sed 's/.*→ *//')
  if git ls-remote "https://github.com/$A" HEAD >/dev/null 2>&1; then ea=SI; else ea=NO; fi
  if git ls-remote "https://github.com/$B" HEAD >/dev/null 2>&1; then eb=SI; else eb=NO; fi
  if   [ "$ea" = SI ] && [ "$eb" = SI ]; then l="PAR_REAL_repo-repo"
  elif [ "$ea" = SI ] && [ "$eb" = NO ]; then l="NO_ES_PAR(derecha no existe)"
  elif [ "$ea" = NO ] && [ "$eb" = SI ]; then l="NO_ES_PAR(izquierda no existe)"
  else l="NINGUNO_EXISTE"; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$ORIG" "$A" "$B" "$ea" "$eb" "$l" >> "$OUT"
done < flechas_crudas.tsv
echo "FIN: $(( $(wc -l < "$OUT") - 1 )) pares evaluados"
