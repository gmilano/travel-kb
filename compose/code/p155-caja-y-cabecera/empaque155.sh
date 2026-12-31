#!/usr/bin/env bash
# 155-P3 -- EL CANAL DE EMPAQUETADO. Barre los 6 ficheros de empaquetado sobre las 19 ausencias
# de `ausencias19.tsv` y extrae EL CAMPO DE LICENCIA o LA RUTA que nombre.
# `curl -sI` da 403 en este entorno (`Patron 305`): se usa -o/-w. RED: 19 x 6 = 114 sondas.
set -uo pipefail
cd "$(dirname "$0")"
AUS=../p154-dos-canales/ausencias19.tsv
FICH=(pyproject.toml setup.py package.json DESCRIPTION Cargo.toml composer.json)
: > empaque155.tsv
sonda() { # slug rama fichero -> imprime "codigo" y guarda el cuerpo si 200
  local slug=$1 rama=$2 f=$3
  local url="https://raw.githubusercontent.com/$slug/$rama/$f"
  local dest="cuerpos155/$(echo "$slug" | tr '/' '_')__${rama}__$(echo "$f" | tr '/' '_')"
  local code
  code=$(curl -s -o "$dest" -w '%{http_code}' --max-time 20 "$url")
  [ "$code" = "200" ] || rm -f "$dest"
  echo "$code"
}
while IFS=$'\t' read -r slug rama; do
  [ -n "${slug:-}" ] || continue
  for f in "${FICH[@]}"; do
    code=$(sonda "$slug" "$rama" "$f")
    campo="-"
    if [ "$code" = "200" ]; then
      dest="cuerpos155/$(echo "$slug" | tr '/' '_')__${rama}__$(echo "$f" | tr '/' '_')"
      # campo de licencia O ruta nombrada, leido EN BYTES
      campo=$(grep -ioE '"license"[[:space:]]*:[[:space:]]*(\{[^}]*\}|"[^"]*")|^license[[:space:]]*=[[:space:]]*(\{[^}]*\}|"[^"]*")|^License:.*|license_file[[:space:]]*=.*|license[[:space:]]*=[[:space:]]*"[^"]*"' "$dest" 2>/dev/null | head -2 | tr '\n' ' ' | cut -c1-120)
      [ -n "$campo" ] || campo="200_SIN_CAMPO"
    fi
    printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$f" "$code" "$campo" >> empaque155.tsv
  done
done < "$AUS"
echo "--- sondas: $(wc -l < empaque155.tsv) ---"
