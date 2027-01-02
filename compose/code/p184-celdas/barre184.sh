#!/bin/bash
# pasada 184 -- 184-P5. Lista blanca de manifiestos NO BARRIDA por barre179.sh / barre180.sh.
# Aquellos dos cubrieron: DESCRIPTION pyproject.toml package.json composer.json Cargo.toml setup.cfg
# (medido leyendo los dos guiones). Esta pasada barre los que faltaban:
MANIF="pom.xml build.gradle build.gradle.kts pubspec.yaml go.mod"
cd "$(dirname "$0")" || exit 1
SL=../p179-manifiesto/slugs_limpios.txt
sonda() {
  slug="$1"
  for br in main master; do
    hit=0
    for f in $MANIF; do
      out=$(mktemp)
      code=$(curl -s -o "$out" --max-time 12 -w '%{http_code}' \
             "https://raw.githubusercontent.com/$slug/$br/$f" 2>/dev/null)
      if [ "$code" = "200" ]; then
        hit=1
        bytes=$(wc -c < "$out")
        lic=$(python3 -I lee_lic184.py "$f" < "$out")
        [ -n "$lic" ] && printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$f" "$bytes" "$lic"
      fi
      rm -f "$out"
    done
    [ "$hit" = 1 ] && break
  done
}
export -f sonda; export MANIF
: > manifiesto184.tsv
xargs -a "$SL" -I{} -P 8 bash -c 'sonda "$@"' _ {} >> manifiesto184.tsv 2>/dev/null
echo "--- slugs sondeados: $(wc -l < "$SL") ; declaraciones recuperadas: $(wc -l < manifiesto184.tsv)"
