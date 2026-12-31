#!/usr/bin/env bash
# p163-superlativos — extrae CADA ocurrencia de «más estrellado/a(s)» con su fichero, línea y
# contexto, para clasificarla en clases SIN CAJÓN DE SASTRE.
#
# 163-D2 (defecto propio, impreso por el primer intento de este mismo recuento): la clase
# POSIX `l[ao]s?` casa «la», «lo», «las», «los» y **NO casa «el»**, que es justamente el
# artículo que el recuento buscaba. El primer recuento devolvió **1** — un número pequeño y
# verosímil, no un error. El correcto es **76**. Familia de `retail 89-D6`.
#
# Clases (exhaustivas, excluyentes, cada una con su tamaño publicado):
#   A_CONJUNTO_ENUMERABLE  el conjunto comparado está nombrado Y esta KB lo enumera
#   B_CONJUNTO_NO_ENUMERABLE el conjunto está nombrado pero esta KB no lo enumera
#   C_CONJUNTO_SIN_NOMBRAR el texto no dice de qué conjunto es el máximo
#   D_NO_ES_AFIRMACION     prosa interna, cita de otra pasada, o rótulo de instrumento
set -uo pipefail
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
cd "$(dirname "$0")/../../.." || exit 1
grep -nioE '.{0,120}más estrellad[oa]s?.{0,120}' $FILES
