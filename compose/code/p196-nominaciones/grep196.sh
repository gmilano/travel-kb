#!/usr/bin/env bash
# pasada 196 -- HABITO 194-P1 / Patron 508 / 193-D3: cada hecho candidato se busca en la KB
# ANTES de escribirlo. Los descartes se publican con fichero:linea.
cd "$(git rev-parse --show-toplevel)" || exit 1
C="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
b () { printf "\n### H%-2s %s\n" "$1" "$2"; shift 2; for t in "$@"; do printf "   «%s» -> " "$t"; r=$(grep -nF -- "$t" $C 2>/dev/null | head -2); if [ -z "$r" ]; then echo "SIN ENTRADA"; else echo; echo "$r" | sed 's/^/      /' | cut -c1-150; fi; done; }
b 1  "agente-a-agente cierra venta 2027"     "su propia IA" "agente del viajero negocie" "agent-to-agent"
b 2  "9 % totalmente preparadas"             "9 %" "fully prepared" "totalmente preparad"
b 3  "66 % de los viajes reservados en linea" "66 %" "66%"
b 4  "Amadeus 2032 ano horizonte"            "2032" "horizon year" "año horizonte"
b 5  "Sabre Andreen 2027 servicing"          "Andréen" "Andreen" "Sabre"
b 6  "AI Act 2 ago 2027 gemelos digitales"   "2 de agosto de 2027" "gemelos digitales" "digital twins"
b 7  "AI Act 35 M EUR / 7 %"                 "35 M€" "35 millones" "7 % del volumen"
b 8  "Marriott Bonvoy EMEA 50/41/26"         "Marriott Bonvoy" "26 → 41 → 50" "41 %"
b 9  "barreras hoteleras 46/42/40"           "46 %" "privacidad y seguridad" "sistemas heredados"
b 10 "Accor + IDeaS G3 RMS"                  "Accor" "IDeaS" "G3 Revenue"
b 11 "Finnair Nevio"                         "Finnair" "Nevio"
b 12 "Hyatt app ChatGPT de marca"            "Hyatt" "ChatGPT de marca"
b 13 "IHG-Meta distribucion agentica"        "IHG" "Meta" 
b 14 "Expedia APAC 79 % / 97 %"              "79 %" "97 %"
b 15 "HBX Group"                             "HBX"
b 16 "Peru primer asistente oficial"         "Perú" "Peru"
b 17 "LATAM paridad en linea 2025"           "paridad" "online-offline"
b 18 "Reino Unido toque ligero"              "Reino Unido" "toque ligero" "lighter touch"
b 19 "hoteles independientes invisibles"     "invisibles" "independientes"
b 20 "Google AI Overviews intercepta OTA"    "AI Overviews" "Overviews"
echo; echo "FIN 20 hechos candidatos consultados"
