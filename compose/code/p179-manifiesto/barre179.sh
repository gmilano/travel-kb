#!/bin/bash
# pasada 179 -- 179-P3. Barrer el MANIFIESTO DEL ECOSISTEMA sobre slugs NOASSERTION del censo.
# Guarda contra 89-D7/87-D1: 'dir/fichero' tiene la MISMA FORMA que 'owner/repo'.
IN=noassertion_slugs.txt
OUT=manifiesto179.tsv
: > "$OUT"
# --- guarda de forma: descartar lo que es una RUTA, no un slug ---
grep -vE '^(main|master|refs|blob|tree|raw|heads)/' "$IN" \
 | grep -vE '/(LICENSE|LICENCE|COPYING|NOTICE|README)(\.[a-zA-Z]+)?$' > slugs_limpios.txt
echo "slugs de entrada : $(wc -l < "$IN")"
echo "descartados por FORMA (ruta, no slug): $(( $(wc -l < "$IN") - $(wc -l < slugs_limpios.txt) ))"
grep -E '^(main|master)/|/(LICENSE|LICENCE|COPYING|NOTICE|README)(\.[a-zA-Z]+)?$' "$IN" | sed 's/^/   descartado: /'
echo "slugs a sondear  : $(wc -l < slugs_limpios.txt)"
MANIF="DESCRIPTION pyproject.toml package.json composer.json Cargo.toml setup.cfg"
n=0
while read -r slug; do
  n=$((n+1)); [ "$n" -gt 45 ] && break
  for br in main master; do
    hit=0
    for f in $MANIF; do
      resp=$(curl -s --max-time 15 -w '|%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$f" 2>/dev/null)
      code=${resp##*|}; body=${resp%|*}
      [ "$code" != "200" ] && continue
      hit=1
      bytes=$(printf '%s' "$body" | wc -c)
      # extraer el campo de licencia segun el formato del manifiesto
      case "$f" in
        DESCRIPTION) lic=$(printf '%s' "$body" | grep -iE '^License:' | head -1 | sed 's/^[Ll]icense:[[:space:]]*//');;
        pyproject.toml|Cargo.toml|setup.cfg) lic=$(printf '%s' "$body" | grep -iE '^[[:space:]]*license[[:space:]]*=' | head -1 | sed 's/.*=[[:space:]]*//; s/^[["]//; s/["]\]*$//');;
        package.json|composer.json) lic=$(printf '%s' "$body" | python3 -I -c "
import json,sys
try:
  d=json.load(sys.stdin); v=d.get('license') or d.get('licenses')
  print(v if isinstance(v,str) else (json.dumps(v) if v else ''))
except Exception: print('')
");;
      esac
      [ -n "$lic" ] && printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$f" "$bytes" "$lic" >> "$OUT"
    done
    [ "$hit" = 1 ] && break
  done
done < slugs_limpios.txt
echo "--- recuperadas: $(wc -l < "$OUT") declaraciones"
