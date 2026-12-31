#!/usr/bin/env bash
# Pasada 145 — `145-P4`: una sonda por repositorio de las cinco filas con DOS repos,
# mas `jvde-github/AIS-Catcher-PLUGINS`, el sexto caso NUNCA sondeado (`144-D2`).
#
# `Patron 305`: `curl -sI` detras de este proxy devuelve la respuesta CONNECT del tunel.
# Se usa `curl -s -o /dev/null -w '%{http_code}'` SIEMPRE.
# Leccion de `retail` 89-D9: se barren 16 grafias x 2 ramas. Cuatro no son evidencia de ausencia.
set -u
GRAFIAS="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md LICENSE.rst COPYING COPYING.txt \
license LICENSE-MIT LICENSE.MIT LICENSE-APACHE NOTICE COPYRIGHT LICENSE.html LICENSE.template"
REPOS="yealexchen/flyai alibaba-flyai/flyai-skill \
AccessMap/accessmap AccessMap/accessmap-webapp \
wmo-im/iwxxm wmo-im/BUFR4 \
DATEX-II-EU/Extensions DATEX-II-EU/datexiimodel \
TaskarCenterAtUW/workspaces-backend TaskarCenterAtUW/workspaces-frontend \
jvde-github/AIS-Catcher-PLUGINS"

for slug in $REPOS; do
  echo "=============================================================="
  echo "## $slug"
  # 1) EXISTENCIA — ls-remote, no la API
  if git ls-remote --exit-code "https://github.com/$slug" HEAD >/dev/null 2>&1; then
    echo "   existencia (git ls-remote) : VIVO"
  else
    echo "   existencia (git ls-remote) : 🔴 NO RESUELVE"
    continue
  fi
  hit=0
  for br in main master; do
    for g in $GRAFIAS; do
      url="https://raw.githubusercontent.com/$slug/$br/$g"
      code=$(curl -s -o /tmp/claude-0/body.$$ -w '%{http_code}' --max-time 20 "$url")
      if [ "$code" = "200" ]; then
        b=$(wc -c < /tmp/claude-0/body.$$)
        echo "   ✅ $br/$g  200  ${b} B"
        head -c 300 /tmp/claude-0/body.$$ | tr '\n' ' ' | sed 's/  */ /g'
        echo
        hit=$((hit+1))
      fi
    done
  done
  [ "$hit" -eq 0 ] && echo "   🔴 CERO concesion en 16 grafias x 2 ramas (32 rutas)"
done
rm -f /tmp/claude-0/body.$$
