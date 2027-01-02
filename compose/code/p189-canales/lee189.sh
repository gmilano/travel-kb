#!/bin/bash
# pasada 189 -- lee la CONCESION DEL CUERPO. Sonda escalonada:
#  nivel 1: 9 grafias sobre HEAD (cubre el caso normal con 9 peticiones)
#  nivel 2: solo si el nivel 1 falla, las mismas 9 sobre `main` y `master`
# `89-D9` / `187-D8`: 4 grafias NO miden ausencia; esta KB ha pagado la trampa 6 veces.
GRAFIAS="LICENSE LICENSE.md LICENCE LICENCE.md LICENSE.txt COPYING COPYING.txt license LICENSE-MIT"
printf 'slug\trama\tfichero\tbytes\tsha12\tfamilia_en_el_cuerpo\n' > concesiones189.tsv
while read -r s; do
  [ -z "$s" ] && continue
  found=""
  for rama in HEAD main master; do
    for g in $GRAFIAS; do
      b=$(curl -s --max-time 15 -w '\n%{http_code}' "https://raw.githubusercontent.com/$s/$rama/$g")
      code=$(printf '%s' "$b" | tail -1)
      if [ "$code" = "200" ]; then
        txt=$(printf '%s' "$b" | head -n -1)
        n=$(printf '%s' "$txt" | wc -c)
        sha=$(printf '%s' "$txt" | sha256sum | cut -c1-12)
        fam=$(printf '%s' "$txt" | grep -oiE 'MIT License|Permission is hereby granted, free of charge|Apache License[, ]*Version 2\.0|GNU AFFERO GENERAL PUBLIC LICENSE|GNU LESSER GENERAL PUBLIC LICENSE|GNU GENERAL PUBLIC LICENSE|Mozilla Public License|Redistribution and use in source and binary forms|ISC License|BSD 3-Clause|BSD 2-Clause|CC0 1\.0|Creative Commons|Eclipse Public License|European Union Public Licence|This is free and unencumbered' | head -1)
        ver=$(printf '%s' "$txt" | grep -oiE 'Version [0-9]\.[0-9]|version [0-9],? (or any later|or later|only)|v[0-9]\b' | head -1)
        printf '%s\t%s\t%s\t%s\t%s\t%s | %s\n' "$s" "$rama" "$g" "$n" "$sha" "${fam:-SIN-FAMILIA}" "${ver:-sin-version}" >> concesiones189.tsv
        found=1; break
      fi
    done
    [ -n "$found" ] && break
  done
  [ -z "$found" ] && printf '%s\t-\tNINGUNA(9x3)\t0\t-\t-\n' "$s" >> concesiones189.tsv
done
echo "FIN"
