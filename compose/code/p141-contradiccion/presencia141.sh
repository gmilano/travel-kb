#!/usr/bin/env bash
# `141-P4` / `141-P5` -- presencia en la KB de todo slug devuelto por las 8 consultas.
# Controles PRIMERO: 2 positivos (deben dar "YA PRESENTE") y 2 NEGATIVOS NUEVOS (deben dar "no presente").
cd "$(dirname "$0")/../../.." || exit 1
F=(agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
   verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md)
chk(){ if grep -qF "github.com/$1" "${F[@]}" 2>/dev/null; then echo "YA PRESENTE  $1"; else echo "no presente  $1"; fi; }
echo "=== CONTROLES, ANTES DEL VEREDICTO ==="
echo "-- 2 POSITIVOS (deben decir YA PRESENTE) --"; chk "odoo/odoo"; chk "TelivityAI/otaip"
echo "-- 2 NEGATIVOS NUEVOS (deben decir no presente) --"; chk "inventado141/no-existe-xyz"; chk "zzz-p141/slug-fabricado"
echo; echo "=== LOS SLUGS DEVUELTOS POR LAS 8 CONSULTAS ==="
echo "--- canal GLOBAL ---"
for s in yealexchen/flyai virajmishra1/wander-agent zero-to-mastery/travel-guide \
         RajveerSingh-24/ai_travel_agent carlyrichmond/context-engineering-ai-agent \
         pydevcasts/travelai TelivityAI/otaip alibaba-flyai/flyai-skill \
         michaelpersonal/trip-optimizer Trunks820/Yuntu All-Hands-AI/OpenHands \
         browser-use/browser-use FoundationAgents/MetaGPT; do chk "$s"; done
echo "--- canal REGIONAL (NA / EMEA / APAC / LATAM) ---"
for s in alibaba-flyai/flyai-skill; do chk "$s"; done
