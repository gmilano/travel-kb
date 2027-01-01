#!/usr/bin/env bash
# 171-P1 step 1: find, for each slug, the branch serving a README and how many health terms it carries.
# The VOCABULARY IS EXTRACTED FROM posicion171.sh ITSELF so the two steps cannot drift apart.
set -u
VOC=$(grep '^VOC=' posicion171.sh | sed "s/^VOC='//; s/'$//")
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
xargs -P 12 -I{} bash -c 'probe "$@"' _ {} < poblacion_201_400.txt
