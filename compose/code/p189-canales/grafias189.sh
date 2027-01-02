#!/bin/bash
# pasada 189 -- 89-D9 / 188-D9: 9 grafias NO prueban ausencia. Barrido ANCHO.
G="LICENSE LICENSE.md LICENCE LICENCE.md LICENSE.txt LICENSE-MIT LICENSE-APACHE COPYING COPYING.txt COPYING.LESSER license license.md License License.md LICENSE.rst NOTICE notice COPYRIGHT copyright LICENSES/MIT.txt doc/LICENSE docs/LICENSE .github/LICENSE"
for s in "$@"; do
  echo "--- $s ---"; hit=0
  for rama in HEAD main master develop; do
    for g in $G; do
      c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 12 "https://raw.githubusercontent.com/$s/$rama/$g")
      [ "$c" = "200" ] && { echo "    ✅ $rama:$g (200)"; hit=1; }
    done
  done
  [ $hit -eq 0 ] && echo "    🔴 NINGUNA de $(echo $G | wc -w) grafias x 4 ramas"
done
