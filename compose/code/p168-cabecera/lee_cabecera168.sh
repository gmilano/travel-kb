#!/usr/bin/env bash
# 168-P1 - nominacion 1 de la 167 (167-D2): el piso de salud mide COMMITS, no INTENCION.
# Barre los primeros 400 B del README de cada slug y busca un aviso de abandono EN PROSA.
# Vocabulario MULTILINGUE desde el principio (167-D3 / 89-D9: una sonda estrecha no es
# evidencia de ausencia). curl -sI es 403 aqui: se usa -o fichero -w '%{http_code}'.
# 🔴 LIMITE DE FRONTERA DE PALABRA: 'eol' como SUBCADENA casa 'Seoul', 'Napoleon', 'neolithic'.
# Los terminos cortos y ambiguos van con \b; las frases largas van como subcadena.
GRAFIAS=(README.md readme.md README README.rst README.txt Readme.md README.markdown docs/README.md)
RAMAS=(main master)
# frases largas: subcadena, sin frontera
FRASES='no longer maintained|not maintained|no longer actively|no longer supported|sin mantenimiento|não é mais mantido|nao e mais mantido|este projeto não|项目不在维护|项目不再维护|不在维护|不再维护'
# terminos cortos: FRONTERA DE PALABRA obligatoria
CORTOS='\b(eol|unmaintained|deprecated|archived|abandoned|discontinued|obsolete)\b'
TMP=$(mktemp)
while read -r slug; do
  [ -z "$slug" ] && continue
  got=""; via=""
  for rama in "${RAMAS[@]}"; do
    for g in "${GRAFIAS[@]}"; do
      code=$(curl -s -o "$TMP" -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$rama/$g")
      if [ "$code" = "200" ]; then got=1; via="$rama/$g"; break 2; fi
    done
  done
  if [ -z "$got" ]; then echo -e "$slug\t-\tSIN_README_EN_16_SONDAS\t0"; continue; fi
  head -c 400 "$TMP" > "$TMP.400"
  h1=$(grep -oiE "$FRASES" "$TMP.400" 2>/dev/null | sort -u | tr '\n' ';')
  h2=$(grep -oiE "$CORTOS"  "$TMP.400" 2>/dev/null | sort -u | tr '\n' ';')
  hit="$h1$h2"
  [ -z "$hit" ] && hit="LIMPIA"
  echo -e "$slug\t$via\t$hit\t$(wc -c < "$TMP.400")"
done < "$1"
rm -f "$TMP" "$TMP.400"
