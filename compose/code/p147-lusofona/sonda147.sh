#!/usr/bin/env bash
# 147-P2: barrido de grafias de fichero de concesion sobre los 20 primeros de la
# enumeracion lusofona POR `updated`. Rama resuelta ANTES (Receta P146-1) — y aqui
# sale GRATIS: `search/repositories` ya devuelve `default_branch`.
# Patron 305: NUNCA `curl -sI` detras de este proxy. Se pide %{http_code}.
IN="$1"; OUT="$2"
GRAFIAS=(LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENSE.rst
         COPYING COPYING.txt license license.md LICENSE-MIT MIT-LICENSE
         REUSE.toml LICENSES/MIT.txt)
: > "$OUT"
while IFS=$'\t' read -r slug rama; do
  [ -z "$slug" ] && continue
  hit=""
  for g in "${GRAFIAS[@]}"; do
    code=$(curl -s -o /dev/null -w '%{http_code}' \
      "https://raw.githubusercontent.com/$slug/$rama/$g")
    if [ "$code" = "200" ]; then hit="$g"; break; fi
  done
  if [ -n "$hit" ]; then
    bytes=$(curl -s "https://raw.githubusercontent.com/$slug/$rama/$hit" | wc -c)
    printf '%s\t%s\t200\t%s\t%s\n' "$slug" "$rama" "$hit" "$bytes" >> "$OUT"
  else
    printf '%s\t%s\t000\t-\t0\n' "$slug" "$rama" >> "$OUT"
  fi
done < "$IN"
echo "SONDA147_TERMINADA"
