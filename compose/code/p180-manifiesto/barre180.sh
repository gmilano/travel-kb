#!/bin/bash
# pasada 180 -- 180-P4. Seguir el PUNTERO (Patron 425) en los 101 slugs NOASSERTION que la 179 NO sondeo.
# barre179.sh cortaba en el slug 45 ([ "$n" -gt 45 ] && break). Aqui se sondean del 46 al 146.
# 🔴 ARREGLADO el defecto que 180-P5 demuestra: el `sed` de la 179 dejaba `Apache-2.0"}` y `MIT" }`.
#    Aqui el valor se extrae con Python y se CLASIFICA en GRANT (concede) vs PUNTERO (apunta a fichero).
cd "$(dirname "$0")" || exit 1
SL=../p179-manifiesto/slugs_limpios.txt
OUT=manifiesto180.tsv
: > "$OUT"
MANIF="DESCRIPTION pyproject.toml package.json composer.json Cargo.toml setup.cfg"
n=0
while read -r slug; do
  n=$((n+1))
  [ "$n" -le 45 ] && continue          # los 45 primeros ya los hizo la 179
  [ "$n" -gt 146 ] && break
  for br in main master; do
    hit=0
    for f in $MANIF; do
      code=$(curl -s -o /tmp/p180body --max-time 12 -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$f" 2>/dev/null)
      [ "$code" != "200" ] && continue
      hit=1
      bytes=$(wc -c < /tmp/p180body)
      lic=$(python3 -I lee_lic180.py "$f" < /tmp/p180body)
      [ -n "$lic" ] && printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$f" "$bytes" "$lic" >> "$OUT"
    done
    [ "$hit" = 1 ] && break
  done
done < "$SL"
echo "--- sondeados: slugs 46..146 ; declaraciones recuperadas: $(wc -l < "$OUT")"
