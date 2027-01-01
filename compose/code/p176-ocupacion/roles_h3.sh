#!/usr/bin/env bash
# pasada 176 -- 176-P1, segunda parte. Hipotesis: "### N." cumple DOS ROLES en el mismo
# fichero: (a) numero CANONICO de tendencia, citado desde otros ficheros, y (b) ordinal
# INTERNO de un bloque "## Añadido ... (pasada NN)". Se decide por el bloque H2 que lo contiene.
set -u
cd "$(dirname "$0")/../../.." || exit 1
awk '
  /^## / { bloque = $0; sub(/^## /, "", bloque); n_h2++ }
  /^### [0-9]+\./ {
    id = $2; sub(/\.$/, "", id)
    rol = (n_h2 == 0) ? "CANONICO_SIN_H2" : ((bloque ~ /^(Añadido|Nominaciones|Pasada)/) ? "ORDINAL_DE_PASADA" : "CANONICO_TENDENCIA")
    printf "%s\t%s\t%s\n", id, rol, bloque
  }
' intel/trends.md
