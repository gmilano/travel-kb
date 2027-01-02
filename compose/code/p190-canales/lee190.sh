#!/usr/bin/env bash
# pasada 190 -- lee la concesion DEL CUERPO. 9 grafias x 3 ramas = 27 sondas por slug.
# 89-D9 (septima vez) + 190-P3: COPYING y COPYING.LESSER son de PRIMER NIVEL, no de rescate.
# curl -sI inservible (22.a pasada): -o /dev/null -w '%{http_code}'.
set -u
s="$1"
for g in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING COPYING.LESSER LICENSE-MIT LICENSE-APACHE license.txt; do
  for r in HEAD main master; do
    u="https://raw.githubusercontent.com/$s/$r/$g"
    c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "$u" 2>/dev/null)
    if [ "$c" = "200" ]; then
      body=$(curl -s --max-time 15 "$u" 2>/dev/null)
      b=$(printf '%s' "$body" | wc -c)
      t=$(printf '%s' "$body" | head -c 300 | tr '\n\t' '  ' | sed 's/  */ /g')
      printf '%s\t%s\t%s\t%s\t%s\n' "$s" "$g" "$r" "$b" "$t"
      exit 0
    fi
  done
done
printf '%s\t-\t-\t0\tNINGUNA(9x3)\n' "$s"
