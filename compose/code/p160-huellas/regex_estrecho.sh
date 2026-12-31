#!/usr/bin/env bash
# pasada 160 - cota 160-P4. CERO RED.
# Barre TODO script commiteado bajo compose/code/ buscando regex que no pueden
# casar el texto que existen para encontrar:
#  (A) un caracter MULTIBYTE dentro de una expresion entre corchetes  -> familia 160-D1
#  (B) un separador de UN caracter (.? / ' ?') donde el corpus escribe DOS -> familia 84-D1
set -u
cd "$(dirname "$0")/../../.." || exit 1
mapfile -t FILES < <(git ls-files 'compose/code/*' | grep -E '\.(sh|py|awk|pl)$' | sort)
echo "scripts commiteados bajo compose/code/: ${#FILES[@]}"
echo
echo "=== (A) caracter multibyte DENTRO de corchetes ==="
hitA=0
for f in "${FILES[@]}"; do
  # lineas con [...] que contienen al menos un byte >= 0x80
  out=$(perl -ne 'if (/\[[^]]*\]/) { $g=$&; if ($g =~ /[\x80-\xff]/) { printf("%d:%s\n",$.,$_) } }' "$f" 2>/dev/null)
  if [ -n "$out" ]; then hitA=$((hitA+1)); echo "--- $f"; printf '%s\n' "$out" | sed 's/^/    /' | cut -c1-150; fi
done
echo "ficheros con (A): $hitA"
echo
echo "=== (B) separador de UN caracter entre un token y '#' ==="
hitB=0
for f in "${FILES[@]}"; do
  out=$(grep -nE '(ruido|Ruido|serie|Serie)[^#]{0,6}\.\?#|\.\?#' "$f" 2>/dev/null)
  if [ -n "$out" ]; then hitB=$((hitB+1)); echo "--- $f"; printf '%s\n' "$out" | sed 's/^/    /' | cut -c1-150; fi
done
echo "ficheros con (B): $hitB"
