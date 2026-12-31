#!/usr/bin/env bash
# 162-P6. Separa superlativos que AFIRMAN SOBRE EL MUNDO de la prosa interna del documento.
# La clase descartada se publica CON SU TAMAÑO (lección de retail p89: un cajón de sastre
# dentro del denominador hace que la cota no mida nada).
F="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
SUP="el único|la única|el primero|la primera|el primer|el mayor|el más|la más"
INTERNO='vez|veces|búsqueda|consulta|llamada|línea|líneas|página|reunión|pasada|fichero|ficheros|celda|celdas|fila|filas|columna|sección|tabla|abajo|arriba|de los|de las|de ellos|de ellas|que|cuyo|en que|momento|parte|cosa|caso de|ejemplo'
MUNDO='región|regiones|marco|marcos|ley|leyes|norma|normativa|regulación|operador|operadores|plataforma|plataformas|base|repo|repositorio|mercado|mercados|país|países|estándar|proveedor|proveedores|gds|aerolínea|aerolíneas|hotel|cadena|agente|agentes|motor|jurisdicción|empresa|actor|actores|estrellado|grande|usado|adoptado|barata|cara|alta|alto'
for f in $F; do
  grep -noniE "($SUP)( [a-záéíóúñ]+){1,2}" "$f" 2>/dev/null | while IFS=: read -r ln frag; do
    g=$(printf '%s' "$frag" | tr 'A-ZÁÉÍÓÚÑ' 'a-záéíóúñ' | sed -E 's/\*+//g')
    head=$(printf '%s' "$g" | sed -E "s/^($SUP) *//")
    if printf '%s' "$head" | grep -qE "^($MUNDO)\b"; then cls=MUNDO
    elif printf '%s' "$head" | grep -qE "^($INTERNO)\b"; then cls=INTERNO
    else cls=OTRO; fi
    printf '%s\t%s\t%s\t%s\n' "$cls" "$f" "$ln" "$g"
  done
done
