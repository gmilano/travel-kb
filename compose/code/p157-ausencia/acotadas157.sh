#!/usr/bin/env bash
# 157-P5 -- la concesion ACOTADA como clase. CERO RED: solo cuerpos ya descargados.
#
# DEFECTO EVITADO (156-D4, medido en ESTA pasada antes de usar el detector): de 16 patrones
# candidatos, TRES disparan dentro del TEXTO VERBATIM y hubo que retirarlos --
#   "excluding"        -> 3 apariciones en el Apache-2.0 canonico
#   "applies only to"  -> 1 aparicion  en el Apache-2.0 canonico
#   "limited to the"   -> 1 aparicion  en el MIT canonico
# Un detector con esos tres habria marcado como ACOTADO practicamente todo cuerpo Apache.
PAT='code only|only the code|does not cover|is distributed under|is licensed under|for the avoidance of doubt|commercial licen[cs]e|enterprise licen[cs]e|all other files|all other content|dataset is|the dataset'
find compose/code -type d -name 'cuerpos*' -print0 \
  | xargs -0 grep -rliE "$PAT" 2>/dev/null | sort -u
