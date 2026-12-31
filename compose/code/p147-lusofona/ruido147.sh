#!/usr/bin/env bash
# Extractor de serie de ruido CONSCIENTE DEL RANGO.
# 147-D1: '#NNN-#MMM' leido por /#[0-9]+/ devuelve solo el extremo IZQUIERDO.
# Consecuencia medida: la cabeza viva #85 se reporto AUSENTE de los ocho ficheros
# y el maximo bajo etiqueta se reporto 241 en vez de 245. Ambos en direccion de ausencia.
cd "$(dirname "$0")/../../.."
echo "## todas las etiquetas, con rango expandido"
grep -rhoE '(Censo|Serie) de ruido #[0-9]+(–#[0-9]+)?' --include='*.md' . \
 | grep -oE '#[0-9]+' | tr -d '#' | sort -n | uniq -c | sort -k2 -n | tail -6
echo "## maximo bajo etiqueta (rango expandido)"
grep -rhoE '(Censo|Serie) de ruido #[0-9]+(–#[0-9]+)?' --include='*.md' . \
 | grep -oE '#[0-9]+' | tr -d '#' | sort -n | tail -1
echo "## reparto de #86 en los OCHO entregables"
for f in agents/top.md agents/trending.md repos/foundations.md repos/trending.md \
         verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md; do
  printf "%-26s %s\n" "$f" "$(grep -coE '(Censo|Serie) de ruido #(86|[0-9]+–#86)\b' "$f")"
done
