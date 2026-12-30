#!/bin/sh
slug="$1"; rama="$2"
for p in "ENTERPRISE-LICENSE.md" "LICENSE-ENTERPRISE.md" "COMMERCIAL-LICENSE.md" "ee/LICENSE" "LICENSE.enterprise"; do
  out=$(curl -s --max-time 20 -o /dev/null -w '%{http_code} %{size_download}' "https://raw.githubusercontent.com/$slug/$rama/$p" 2>/dev/null)
  code=$(echo "$out" | cut -d' ' -f1); size=$(echo "$out" | cut -d' ' -f2)
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$p" "${code:-ERR}" "${size:-0}"
done
