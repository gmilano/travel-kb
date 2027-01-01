#!/usr/bin/env bash
# Verifica candidatos: existencia (git ls-remote, SIN tuberia), metadatos (search/repositories)
# y CONCESION LEIDA DEL FICHERO (raw). Nunca usa curl -sI: 164-D0.
out="candidatos164.tsv"; : > "$out"
for slug in "$@"; do
  if timeout 60 git ls-remote "https://github.com/$slug" HEAD >/tmp/lsr.$$ 2>/dev/null; then ex=0; else ex=$?; fi
  head=$(awk '{print $1; exit}' /tmp/lsr.$$ 2>/dev/null); rm -f /tmp/lsr.$$
  if [ "$ex" -ne 0 ]; then printf '%s\tNO_EXISTE\t-\t-\t-\t-\t-\t-\n' "$slug" >> "$out"; continue; fi
  meta=$(timeout 60 gh api -X GET search/repositories -f q="repo:$slug" -f per_page=1 \
          --jq '[.items[0].archived,.items[0].fork,.items[0].stargazers_count,.items[0].pushed_at,(.items[0].license.spdx_id//"null"),.items[0].default_branch]|@tsv' 2>/dev/null)
  [ -z "$meta" ] && meta=$(printf 'APIERR\tAPIERR\tAPIERR\tAPIERR\tAPIERR\tAPIERR')
  br=$(printf '%s' "$meta" | cut -f6); [ -z "$br" ] || [ "$br" = APIERR ] && br=main
  grant="SIN_FICHERO"; gbytes=0
  for f in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt LICENSE-MIT License license.md NOTICE; do
    for b in "$br" main master; do
      code=$(timeout 45 curl -s -o /tmp/lic.$$ -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$b/$f" 2>/dev/null)
      if [ "$code" = 200 ]; then
        gbytes=$(wc -c < /tmp/lic.$$ | tr -d ' ')
        grant="$f@$b"
        fam=UNKNOWN
        grep -qi 'MIT License' /tmp/lic.$$ && fam=MIT
        grep -qi 'Apache License' /tmp/lic.$$ && fam=Apache-2.0
        grep -qiE 'BSD' /tmp/lic.$$ && fam=BSD
        grep -qi 'GNU AFFERO' /tmp/lic.$$ && fam=AGPL-3.0
        grep -qiE 'GNU GENERAL PUBLIC' /tmp/lic.$$ && fam=GPL
        grep -qi 'Mozilla Public' /tmp/lic.$$ && fam=MPL-2.0
        # ES/PT: nominacion 7, heredada de retail p89 y nunca ejecutada en travel
        grep -qiE 'PROPIETARIO|TODOS LOS DERECHOS RESERVADOS|TODOS OS DIREITOS RESERVADOS' /tmp/lic.$$ && fam=PROPIETARIO_ES_PT
        grep -qiE 'Licencia P.blica General|Licen.a P.blica Geral' /tmp/lic.$$ && fam=GPL_ES_PT
        rm -f /tmp/lic.$$
        printf '%s\tEXISTE\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$meta" "$grant" "$gbytes" "$fam" "$head" | tr -s '\t' '\t' >> "$out"
        break 2
      fi
      rm -f /tmp/lic.$$
    done
  done
  [ "$grant" = SIN_FICHERO ] && printf '%s\tEXISTE\t%s\tSIN_FICHERO\t0\tSIN_CONCESION\t%s\n' "$slug" "$meta" "$head" >> "$out"
done
cat "$out"
