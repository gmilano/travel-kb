#!/usr/bin/env bash
# pasada 159 — mide los BYTES del fichero de licencia de los cuatro repositorios
# que esta KB publicaba con la huella COMPARTIDA 11.041 B / `6fd8d5f09ee1`.
#
# Reglas de entorno aplicadas:
#   - `curl -sI` es 403 desde hace 17 pasadas  => `-s -o /dev/null -w '%{http_code}'`
#   - `curl` a github.com es 403 para TODO (158-D4) => la EXISTENCIA se prueba con ls-remote
#   - la rama por defecto se RESUELVE, no se supone (`ls-remote --symref`)
set -u
SLUGS="TelivityAI/otaip MobilityData/gtfs-validator MobilityData/gtfs dbinfrago/openstation-docs"
printf '%-30s|%-7s|%-5s|%-5s|%-7s|%s\n' slug rama refs http bytes sha256_12
for s in $SLUGS; do
  br=$(git ls-remote --symref "https://github.com/$s" HEAD 2>/dev/null \
        | awk '/^ref:/{sub("refs/heads/","",$2); print $2}')
  refs=$(git ls-remote "https://github.com/$s" 2>/dev/null | wc -l)
  out=$(mktemp)
  code=$(curl -s -o "$out" -w '%{http_code}' \
        "https://raw.githubusercontent.com/$s/${br:-main}/LICENSE")
  if [ "$code" = "200" ]; then
    printf '%-30s|%-7s|%-5s|%-5s|%-7s|%s\n' "$s" "${br:-?}" "$refs" "$code" \
      "$(wc -c < "$out")" "$(sha256sum "$out" | cut -c1-12)"
  else
    printf '%-30s|%-7s|%-5s|%-5s|%-7s|%s\n' "$s" "${br:-?}" "$refs" "$code" - -
  fi
  rm -f "$out"
done

# CONTROL POSITIVO obligatorio (ningun cero sin control en la misma corrida)
echo "--- control positivo: apache/ofbiz debe tener refs > 0 ---"
echo "refs: $(git ls-remote https://github.com/apache/ofbiz 2>/dev/null | wc -l)"
# CONTROL NEGATIVO, y su LIMITE declarado
echo "--- control negativo: repo inventado ---"
git ls-remote https://github.com/qqzzyx-no-existe-159/nada 2>&1 | head -1
echo "LIMITE: ls-remote pide credenciales ante un repo inexistente, asi que NO"
echo "distingue 'no existe' de 'privado' (familia de 95-D4 y 158-D4)."
