#!/bin/bash
# Regla de la nominacion 5 de la 142 (`Patron 300`): antes de numerar un patron,
# medir si el canal YA esta publicado en esta KB. CERO RED.
cd "$(dirname "$0")/../../.." || exit 1
F="compose/patterns.md agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
   verticals/solutions.md intel/market.md intel/trends.md"
probe() {
  n=$(grep -riE -c "$2" $F 2>/dev/null | awk -F: '{s+=$2} END{print s+0}')
  printf '%-52s %5s  %s\n' "$1" "$n" "$([ "$n" -eq 0 ] && echo '*** CANAL NUEVO ***' || echo 'ya publicado -> NO numerar')"
}
echo "=== ¿esta ya publicado el canal? (grep sobre los 8 ficheros) ==="
probe "cita de una celda contada como la celda"      "cita (de una celda|de si misma|de sí misma).{0,40}(cuenta|contad)"
probe "censo valido solo en su commit"               "censo.{0,40}(solo|sólo) (en|valido|válido).{0,20}commit"
probe "el CAMPO de la fila decide el significado"    "(campo|columna).{0,30}(decide|determina).{0,30}(significado|sentido)"
probe "columna «antes» de tabla de correccion"       "columna .antes."
probe "frontera por UN SOLO lado"                    "frontera por (un solo|un único|el otro) lado"
probe "el arreglo simetrico SOBRECORRIGE"            "(sobrecorrig|sobre-corrig|over-correc)"
probe "vocabulario ciego al PROPIO IDIOMA de la KB"  "ciego al (propio )?idioma"
probe "verdad ACOTADA entre dos instrumentos"        "(acotad|bracket).{0,30}(entre dos|dos instrumentos)"
probe "obligacion de PRODUCTO junto al repo"         "obligaci[oó]n de producto"
probe "sinonimos en el bloqueo, opuestos al remediar" "opuest.{0,40}remedi"
