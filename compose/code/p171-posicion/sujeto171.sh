#!/usr/bin/env bash
# 170-P5: the SUBJECT channel of Receta P168-4 over 200 rows, requiring >=3 vocabulary
# coincidences per repository before the repo counts as a firing.
# 168-D4: normalise with tr '\n' ' ' first.  168-D5: \b mandatory on short terms.
set -u
VOC='\bis now archived\b|\bno longer maintained\b|\bno longer actively maintained\b|\bunmaintained\b|\bnot maintained\b|\bdeprecated\b|\bread.only\b|\babandoned\b|\bdiscontinued\b|\bsunset\b|\bend of life\b|\bEOL\b|\bsuperseded\b|\bproject is dead\b|\barchived\b|\bfrozen\b|\bsin mantenimiento\b'
printf 'slug\trama\tn_coincidencias\tterminos\n'
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  for r in main master; do
    c=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$r/README.md")
    if [ "$c" = "200" ]; then
      b=$(curl -s "https://raw.githubusercontent.com/$slug/$r/README.md" | tr '\n' ' ')
      n=$(printf '%s' "$b" | grep -oiE "$VOC" | wc -l)
      t=$(printf '%s' "$b" | grep -oiE "$VOC" | tr 'A-Z' 'a-z' | sort -u | tr '\n' ';')
      printf '%s\t%s\t%s\t%s\n' "$slug" "$r" "$n" "${t:--}"
      break
    fi
  done
done
