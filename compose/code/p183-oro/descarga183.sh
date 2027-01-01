#!/bin/bash
# Re-descarga los 88 cuerpos de licencia que la 182 NO versiono (ver sobre 183, § 4).
# Guarda cada cuerpo en cuerpos/<owner>__<repo>__<fichero> para que la 184 NO tenga que repetir esto.
OBJ="$1"; OUT="$2"
: > descarga183.log
while IFS=$'\t' read -r slug rama fich; do
  [ -z "$slug" ] && continue
  dest="$OUT/$(echo "$slug" | tr '/' '_')__${fich}"
  code=$(curl -s -o "$dest" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$rama/$fich")
  if [ "$code" = "200" ]; then bytes=$(wc -c < "$dest"); else bytes=0; rm -f "$dest"; fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$fich" "$code" "$bytes" >> descarga183.log
done < "$OBJ"
