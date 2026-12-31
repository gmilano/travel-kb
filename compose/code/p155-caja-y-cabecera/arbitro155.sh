#!/usr/bin/env bash
# 155-P6 -- EL ARBITRO DE EXISTENCIA ES SENSIBLE A LA CAJA (154-D5: README.md da 404 y readme.md
# da 200 en el mismo commit de nvda). `Patron 356` declararia MUERTO un repositorio VIVO.
# Poblacion: los slugs que ESTE catalogo publica como MUERTOS (excluidos los controles inventados).
set -uo pipefail
cd "$(dirname "$0")"
GRAF=(README.md readme.md Readme.md README.rst)
RAMAS=(main master)
: > arbitro155.tsv
arb() { # slug  etiqueta
  local slug=$1 et=$2 vivo="-"
  for r in "${RAMAS[@]}"; do
    for g in "${GRAF[@]}"; do
      local dest="cuerpos155/ARB_$(echo "$slug" | tr '/' '_')__${r}__${g}"
      local code; code=$(curl -s -o "$dest" -w '%{http_code}' --max-time 20 \
          "https://raw.githubusercontent.com/$slug/$r/$g")
      if [ "$code" = "200" ]; then
        printf '%s\t%s\t%s\t200\t%s B\t%s\n' "$slug" "$r" "$g" "$(wc -c < "$dest")" "$et" >> arbitro155.tsv
        vivo="VIVO"
      else
        rm -f "$dest"
      fi
    done
  done
  [ "$vivo" = "VIVO" ] || printf '%s\t-\t-\t404_EN_8\t-\t%s\n' "$slug" "$et" >> arbitro155.tsv
}
for s in Travel-Code-Inc/mcp-travelcode minical/minical pydevcasts/travelai \
         voyant-travel/voyant s6s8/provodnik.app DIDA-AI/Dida-hotel-MCP-CN \
         SilasUTK/siam-on-cloud jdpangilinan02/family-book opentravel-data/opentraveldata; do
  arb "$s" MUERTO_PUBLICADO
done
# CONTROLES, mismo codigo
arb odoo/odoo CTRL_POSITIVO
arb nvaccess/nvda CTRL_POSITIVO_CAJA
arb gmilano/no-such-repo-control-155 CTRL_NEGATIVO
