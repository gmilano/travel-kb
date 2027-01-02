#!/usr/bin/env bash
# Patron 508 / 194-P1: cada hecho candidato se busca en la KB ANTES de escribirlo.
# Patron 520: >= 3 redacciones y con las palabras DEL FICHERO, no las mias.
cd "$(git rev-parse --show-toplevel)" || exit 1
b(){ printf '\n### H%s %s\n' "$1" "$2"; shift 2
     for q in "$@"; do printf '   [%s] ' "$q"; grep -rn --include='*.md' -i -- "$q" . 2>/dev/null | grep -v '^./compose/predictions' | head -2 | sed 's/^/\n       /' || true; echo; done; }
b 1  "9% preparadas para agentic"            "9 %" "plenamente preparad" "fully prepared" "no se siente preparad"
b 2  "Peru asistente oficial conversacional" "Per[uú]" "asistente de viaje oficial" "South America.s first"
b 3  "Chile app nacional con IA"             "Chile"
b 4  "tarjeta emitida en EE.UU. o Canada"    "tarjeta emitida" "US or Canada" "emitida en EE" "certificacion de adquirentes" "adquirentes"
b 5  "Expedia 79% negocios APAC usan IA"     "79 %" "97 %" "negocios de viaje de APAC"
b 6  "Finnair Nevio Native Order"            "Finnair" "Nevio" "Native Order"
b 7  "Accor IDeaS revenue management"        "Accor" "IDeaS"
b 8  "mercado IA turismo LATAM 93,7M"        "93,7" "93.7" "372,6" "372.6"
b 9  "gemelos digitales de destino 2/8/2027" "gemelo" "digital twin" "2 de agosto de 2027"
b 10 "privacidad 46% / coste 42% hoteles"    "46 %" "42 %"
b 11 "paridad online-offline LATAM 2025"     "paridad" "online-offline" "Phocuswright"
echo; echo "FIN 20$(date +%y)"
