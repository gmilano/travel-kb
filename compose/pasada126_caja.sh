#!/bin/bash
# pasada 126 -- CONTROL: la regla de la nominacion 2 con familia() INSENSIBLE A CAJA.
# 122-D4 arreglo justamente la sensibilidad a caja en las GRAFIAS. familia() sigue
# siendo SENSIBLE. Esta es la pregunta: que admitiria la regla si no lo fuera.
set -u; cd "$(dirname "$0")/.."
for f in compose/pasada126_cuerpos/*; do
  T15="$(head -15 "$f")"
  TL="$(printf '%s' "$T15" | tr 'A-Z' 'a-z')"
  SENS=DESCONOCIDA; INSENS=DESCONOCIDA
  case "$T15" in *"Apache License"*) SENS="Apache-2.0";; *"MIT License"*) SENS="MIT";; esac
  case "$TL"  in *"apache license"*) INSENS="Apache-2.0";; *"mit license"*) INSENS="MIT";; esac
  printf '%-52s sensible=%-12s insensible=%-12s %s\n' "$(basename "$f")" "$SENS" "$INSENS" \
    "$([ "$SENS" != "$INSENS" ] && echo '<<< LA CAJA CAMBIA EL VEREDICTO')"
done
