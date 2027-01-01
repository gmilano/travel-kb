#!/usr/bin/env bash
# For each slug, probe license-file spellings across branches and print SIZE + first 200 chars.
# Channel: raw.githubusercontent (200 in this environment). curl -sI is 403 here -> never used.
set -u
SPELL="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt LICENSE-BUSL LICENSE-BSL LICENSE-APACHE LICENSE-MIT LICENSE-AGPL NOTICE LICENSE-Commercial LICENSE.BUSL"
for slug in "$@"; do
  for br in main master; do
    for f in $SPELL; do
      u="https://raw.githubusercontent.com/$slug/$br/$f"
      code=$(curl -s -o /tmp/lic.$$ -w '%{http_code}' "$u")
      if [ "$code" = "200" ]; then
        sz=$(wc -c < /tmp/lic.$$)
        head1=$(tr '\n' ' ' < /tmp/lic.$$ | cut -c1-160)
        printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$br" "$f" "$sz" "$head1"
      fi
    done
  done
done
rm -f /tmp/lic.$$
