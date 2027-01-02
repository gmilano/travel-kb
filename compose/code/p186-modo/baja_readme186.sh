#!/usr/bin/env bash
# pasada 186 -- 186-P3. Baja el README de cada slug de la muestra. main, luego master.
OUT="$(cd "$(dirname "$0")" && pwd)/readmes"
mkdir -p "$OUT"
baja() {
  slug="$1"; f=$(echo "$slug" | tr '/' '_')
  for rama in main master; do
    for g in README.md readme.md README.rst README; do
      code=$(curl -s -o "$OUT/$f.part" -w '%{http_code}' --max-time 20 \
        "https://raw.githubusercontent.com/$slug/$rama/$g" 2>/dev/null)
      if [ "$code" = "200" ]; then mv "$OUT/$f.part" "$OUT/$f"; echo "OK $slug $rama/$g"; return; fi
    done
  done
  rm -f "$OUT/$f.part"; echo "NO $slug"
}
export -f baja; export OUT
xargs -P 8 -I{} bash -c 'baja "$@"' _ {} < "$(cd "$(dirname "$0")" && pwd)/muestra186.txt"
