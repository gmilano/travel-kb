#!/usr/bin/env bash
# Probe SECOND-grant-file signatures. Records the HTTP CODE for every probe, so a 429/5xx
# is visible as itself and never silently read as "file absent" (lesson 171-D1 / 89-D8).
set -u
slug="$1"
for f in NOTICE LICENSE-MIT LICENSE-APACHE LICENSE-BUSL; do
  code=$(curl -s -m 20 -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/main/$f")
  printf '%s\t%s\t%s\n' "$slug" "$f" "$code"
done
