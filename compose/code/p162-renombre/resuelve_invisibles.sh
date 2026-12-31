#!/usr/bin/env bash
# Separa las TRES causas que la 161 metió en un solo cajón llamado "invisibles":
#   FORK     -> vivo y canónico, pero `search/repositories` EXCLUYE LOS FORKS por defecto
#   NO_CANON -> 422: el nombre no es canónico (renombrado); `ls-remote` sí resuelve por redirección
#   IDO      -> ni search ni ls-remote
# 162-D1: `gh api` escribe el cuerpo del 422 en STDOUT. Hay que comprobar la FORMA
# de la respuesta (tabulador + fork booleano), no si la cadena está vacía.
while read -r s; do
  [ "$s" = "slug" ] && continue
  case "$s" in */|"") continue;; esac
  raw=$(gh api -X GET search/repositories -f q="repo:$s fork:true" -f per_page=3 \
        --jq '.items[]|[.full_name,.fork,.archived,.stargazers_count,.pushed_at[0:10],(.license.spdx_id//"null")]|@tsv' 2>/dev/null | head -1)
  isfork=$(printf '%s' "$raw" | cut -f2)
  if [ "$isfork" = "true" ] || [ "$isfork" = "false" ]; then          # <- forma verificada
    [ "$isfork" = "true" ] && cls=FORK || cls=CANON
    printf '%s\t%s\t%s\n' "$cls" "$s" "$raw"
  elif git ls-remote "https://github.com/$s" HEAD >/dev/null 2>&1; then
    printf 'NO_CANON\t%s\tresuelve por redirección; el nombre canónico NO es legible con los canales de este entorno\n' "$s"
  else
    printf 'IDO\t%s\t-\n' "$s"
  fi
  sleep 1
done
