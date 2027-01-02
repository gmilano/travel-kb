#!/bin/bash
# pasada 192 -- 192-P3 (nominacion 5): partir la columna de concesion en
# fichero_de_concesion vs declaracion, y re-ejecutar la poblacion.
# CERO RED. 191-D5: arrancar en la raiz.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p192-concesion
FICH="agents/top.md repos/foundations.md verticals/solutions.md repos/trending.md agents/trending.md"

# --- A. poblacion de la 191, reproducida con SU comando (189-D2 / Patron 479) ---
grep -hoiE '\| \[`?([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)`?\]\(https://github\.com/[^)]+\)[^|]*\|[^|]*(sin licencia|sin concesi|NINGUNA|no concede)' \
  $FICH 2>/dev/null \
  | grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's|github.com/||' | sort -u > "$OUT/pob191_reproducida.txt"
echo "A) poblacion 191 reproducida: $(wc -l < "$OUT/pob191_reproducida.txt")"

# --- B. FICHERO DE CONCESION ausente: la celda habla del ARCHIVO ---
grep -hoiE '\| \[`?([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)`?\]\(https://github\.com/[^)]+\)[^|]*\|[^|]*(sin fichero|sin archivo|no sirve|404|no existe el fichero|sin LICENSE|sin LICENCE|sin COPYING)' \
  $FICH 2>/dev/null \
  | grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's|github.com/||' | sort -u > "$OUT/fichero_ausente192.txt"
echo "B) fichero_de_concesion ausente: $(wc -l < "$OUT/fichero_ausente192.txt")"

# --- C. DECLARACION ausente: la celda habla de que NO CONCEDE NADA ---
grep -hoiE '\| \[`?([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)`?\]\(https://github\.com/[^)]+\)[^|]*\|[^|]*(no concede|sin concesi|propietari|todos los derechos reservados|proprietary)' \
  $FICH 2>/dev/null \
  | grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's|github.com/||' | sort -u > "$OUT/declaracion_ausente192.txt"
echo "C) declaracion ausente/propietaria: $(wc -l < "$OUT/declaracion_ausente192.txt")"

# --- D. la poblacion PARTIDA: solo los que de verdad no tienen DECLARACION ---
#     (el criterio de la nominacion: la categoria "sin concesion" debe significar UNA cosa)
sort -u "$OUT/declaracion_ausente192.txt" > "$OUT/poblacion192.txt"
echo "D) POBLACION PARTIDA (declaracion): $(wc -l < "$OUT/poblacion192.txt")"

# --- E. falsos positivos conocidos: los que SI tienen fichero grande ---
echo "E) interseccion fichero_ausente & declaracion_ausente: $(comm -12 "$OUT/fichero_ausente192.txt" "$OUT/declaracion_ausente192.txt" | wc -l)"
echo "E) solo en fichero_ausente (no niegan concesion): $(comm -23 "$OUT/fichero_ausente192.txt" "$OUT/declaracion_ausente192.txt" | wc -l)"
echo "FIN"
