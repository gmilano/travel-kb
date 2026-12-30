#!/bin/sh
slug="$1"; rama="$2"
for p in "COMMERCIAL-LICENSE.txt" "COMMERCIAL_LICENSE.md" "COMMERCIAL-LICENCE.md" "LICENSE-COMMERCIAL.md" \
         "COMMERCIAL.md" "ee/LICENSE.md" "enterprise/LICENSE" "ENTERPRISE-LICENSE.txt" "ENTERPRISE_LICENSE.md" \
         "LICENSE-EE" "LICENSE.commercial" "licenses/commercial.md" "LICENSE-BSL" "LICENSE-PREMIUM.md" \
         "DUAL-LICENSE.md" "LICENSING.md" "COMMERCIAL-LICENSING.md" "packages/enterprise/LICENSE"; do
  out=$(curl -s --max-time 20 -o /dev/null -w '%{http_code} %{size_download}' "https://raw.githubusercontent.com/$slug/$rama/$p" 2>/dev/null)
  code=$(echo "$out" | cut -d' ' -f1); size=$(echo "$out" | cut -d' ' -f2)
  [ "$code" = "200" ] && printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$p" "$code" "$size"
done
exit 0
