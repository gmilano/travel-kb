#!/bin/sh
# Sonda de concesion -- pasada 140. 20 grafias sobre la rama que devuelve --symref.
# `89-D9` de retail: cuatro grafias NO son evidencia de ausencia (LICENCE britanica, COPYING).
# 🔴 `curl -sI` NO se usa: `139-P7` midio que su primera linea es la del CONNECT del proxy.
slug="$1"; rama="$2"
for p in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENSE-MIT LICENSE-APACHE \
         COPYING COPYING.txt COPYRIGHT NOTICE license license.md LICENSE.rst \
         docs/LICENSE LICENSES/LICENSE LICENSING.md COMMERCIAL.md ENTERPRISE-LICENSE.md LICENSE.enterprise; do
  out=$(curl -s --max-time 25 -o /dev/null -w '%{http_code} %{size_download}' \
        "https://raw.githubusercontent.com/$slug/$rama/$p" 2>/dev/null)
  code=${out%% *}; size=${out##* }
  [ "$code" = "200" ] && printf '%s\t%s\t%s\t%s\n' "$slug" "$rama" "$p" "$size"
done
exit 0
