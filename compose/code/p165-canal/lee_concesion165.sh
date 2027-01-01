#!/usr/bin/env bash
# Lee la concesion DEL FICHERO. No usa curl -sI (164-D0: devuelve el 200 del CONNECT del proxy).
# Barre muchas grafias x 2 ramas (leccion 89-D9: LICENCE britanica y COPYING).
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENCE.txt COPYING COPYING.txt COPYING.md LICENSE-MIT LICENSE-APACHE LICENSE-2.0.txt license license.txt license.md NOTICE"
for slug in "$@"; do
  hit=0
  for rama in main master; do
    for g in $GRAFIAS; do
      url="https://raw.githubusercontent.com/$slug/$rama/$g"
      code=$(curl -s -o /tmp/lic165.body -w '%{http_code}' "$url" 2>/dev/null)
      if [ "$code" = "200" ]; then
        bytes=$(wc -c < /tmp/lic165.body)
        fam=$(head -c 3000 /tmp/lic165.body | tr 'A-Z' 'a-z')
        f="INDETERMINADA"
        case "$fam" in
          *"apache license"*)            f="Apache-2.0" ;;
          *"mit license"*|*"permission is hereby granted, free of charge"*) f="MIT" ;;
          *"gnu affero"*)                f="AGPL-3.0" ;;
          *"gnu lesser"*)                f="LGPL" ;;
          *"gnu general public"*)        f="GPL" ;;
          *"bsd"*|*"redistribution and use in source and binary"*) f="BSD" ;;
          *"mozilla public"*)            f="MPL-2.0" ;;
          *"open software license"*)     f="OSL-3.0" ;;
        esac
        printf '%s\t%s\t%s\t%s\t%s B\n' "$slug" "$rama" "$g" "$f" "$bytes"
        hit=1
      fi
    done
  done
  [ "$hit" = "0" ] && printf '%s\t-\t-\tSIN_FICHERO_EN_%s_GRAFIAS_x2_RAMAS\t-\n' "$slug" "$(echo $GRAFIAS | wc -w)"
done
