#!/bin/bash
# pasada 188 -- 188-P5: el canal WIKI sondado por EL TRANSPORTE (`.wiki.git`),
# no por grafias de pagina (`187-D5c`). EDICION de wiki187.sh: el paso 2 cambia de
# `raw .../wiki/<slug>/<grafia>` a `git ls-remote https://github.com/<slug>.wiki.git`,
# y cuando el wiki EXISTE se clona para leer sus paginas POR SU NOMBRE REAL.
# `89-D2`: los controles POSITIVOS (odoo, dcm4che) van en la misma corrida.
SRC=/home/user/travel-kb/compose/code/p187-wiki/wiki187.tsv
TMP=${TMP188:-/tmp/w188}
rm -rf "$TMP"; mkdir -p "$TMP"
printf 'slug\twiki_existe\thead_wiki\tpaginas\tdeclara_licencia\n' > wiki188.tsv
sonda() {
  local s=$1 h n pags decl
  h=$(timeout 30 git ls-remote "https://github.com/$s.wiki.git" HEAD 2>/dev/null | awk '{print substr($1,1,12)}')
  if [ -z "$h" ]; then printf '%s\tNO\t\t\t\n' "$s" >> wiki188.tsv; return; fi
  local d="$TMP/$(echo "$s" | tr '/' '_')"
  timeout 60 git clone -q --depth 1 "https://github.com/$s.wiki.git" "$d" 2>/dev/null
  if [ -d "$d" ]; then
    pags=$(cd "$d" && git ls-files | tr '\n' ';')
    decl=$(cd "$d" && grep -rhoiE '\b(MIT License|Apache[- ]2\.0|BSD[- ]?[0-9][- ]?Clause|AGPL[-_ ]?3|LGPL[-_ ]?[23]|GPL[-_ ]?[23]|MPL[- ]?2\.0|ISC License|Unlicense|CC0|CC[- ]BY|EUPL|OSL[- ]?3\.0|proprietary|propietari)\b' . 2>/dev/null | sort -u | tr '\n' ',')
  else
    pags="CLON-FALLIDO"; decl=""
  fi
  printf '%s\tSI\t%s\t%s\t%s\n' "$s" "$h" "${pags:-VACIO}" "${decl:-}" >> wiki188.tsv
}
# controles positivos PRIMERO (89-D2: un control negativo solo es control si algo positivo pasa al lado)
for c in odoo/odoo dcm4che/dcm4chee-arc-light Kamra-PMS/kamra-pms; do sonda "$c"; done
tail -n +2 "$SRC" | cut -f1 | while read -r s; do [ -z "$s" ] && continue; sonda "$s"; done
echo "FIN: $(( $(wc -l < wiki188.tsv) - 1 )) sondas"
