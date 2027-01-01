#!/usr/bin/env bash
# 170-P4: the archival word is only evidence if ITS SUBJECT IS THE PROJECT (Receta P168-4).
# Print a +-120 char window around each hit so the subject can be READ, not assumed.
set -u
while IFS=$'\t' read -r slug arch st pu br rd lang; do
  case "${lang:-}" in ''|'-'|'lengua_de_archivo') continue;; esac
  echo "=============== $slug  (api archived=$arch, push=$pu)"
  curl -s "https://raw.githubusercontent.com/$slug/$rd" | tr '\n' ' ' \
   | grep -oiE '.{0,110}(\bis now archived\b|\bno longer maintained\b|\bunmaintained\b|\bdeprecated\b|\bread.only\b|\bnot maintained\b).{0,110}' \
   | head -3 | sed 's/^/   · /'
done < p4_resultado.tsv
