#!/usr/bin/env bash
# `195`: el paso de grep de `194-P1`, mantenido como HABITO (no como cota).
# 192-D5/89-D6: patrones LITERALES (-F), nunca `.` sin escapar.  CERO RED.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p195-indice
: > "$OUT/grep195.txt"
chk(){ id="$1"; shift
  { printf "%-5s" "$id"; tot=0
    for lit in "$@"; do
      n=$(grep -rnF --include='*.md' -- "$lit" agents repos verticals intel compose 2>/dev/null \
          | grep -v 'predictions_pasada195' | wc -l)
      printf " {%s}=%s" "$lit" "$n"; tot=$((tot+n)); done
    printf "   TOTAL=%s\n" "$tot"; } | tee -a "$OUT/grep195.txt"
}
chk E1 "2 de agosto de 2027" "2027-08-02"
chk E2 "35 millones de euros" "7 % del volumen de negocio global"
chk E3 "Andréen"
chk E4 "ano horizonte" "año horizonte"
chk E5 "Marriott Bonvoy"
chk A1 "97 %" "Expedia"
chk L1 "PromPerú" "primer asistente"
chk L2 "Rappi"
chk L3 "5.800 propiedades"
chk L4 "372,6"
chk N1 "TransPerfect"
chk N2 "Hyatt"
chk N3 "IHG"
chk G1 "agent-to-agent" "agente a agente"
