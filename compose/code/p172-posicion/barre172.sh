#!/usr/bin/env bash
# 172-P3 step 1. Vocabulary EXTRACTED FROM posicion172.sh itself so the two steps cannot drift.
set -u
VOC=$(grep '^VOC=' posicion172.sh | sed "s/^VOC='//; s/'$//")
probe() {
  slug="$1"
  for r in main master; do
    c=$(curl -s -m 25 -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$r/README.md")
    if [ "$c" = "200" ]; then
      b=$(curl -s -m 25 "https://raw.githubusercontent.com/$slug/$r/README.md" | tr '\n' ' ')
      n=$(printf '%s' "$b" | grep -oiE "$VOC" | wc -l | tr -d ' ')
      t=$(printf '%s' "$b" | grep -oiE "$VOC" | tr 'A-Z' 'a-z' | sort -u | tr '\n' ';')
      printf '%s\t%s\t%s\t%s\n' "$slug" "$r" "$n" "${t:--}"
      return
    fi
  done
  printf '%s\tSIN_README\t-\t-\n' "$slug"
}
export -f probe; export VOC
xargs -P 12 -I{} bash -c 'probe "$@"' _ {} < poblacion_401_600.txt
