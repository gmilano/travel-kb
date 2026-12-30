#!/usr/bin/env bash
# `142-P1` — barrido del EJE de `Patrón 296`: REUSE.toml + LICENSES/<ID>.txt
# sobre los 238 slugs que esta KB publica como SIN CONCESION, cada uno EN SU RAMA.
# El codigo real se lee con `curl -s -o /dev/null -w '%{http_code}'`, NUNCA con `curl -sI`
# (medido hoy: `curl -sI` devuelve 200 sobre un 404).
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
RAMAS="$AQUI/../p139-recorte/ramas_1742.tsv"
POB="$AQUI/censo142.json"

GRAFIAS=(
  "REUSE.toml"
  ".reuse/dep5"
  "LICENSES/MIT.txt"
  "LICENSES/Apache-2.0.txt"
  "LICENSES/GPL-3.0-or-later.txt"
  "LICENSES/AGPL-3.0-or-later.txt"
  "LICENSES/BSD-3-Clause.txt"
  "LICENSES/CC0-1.0.txt"
  "LICENSES/CC-BY-4.0.txt"
  "LICENSES/EUPL-1.2.txt"
)

sonda() {  # slug rama grafia -> imprime el codigo HTTP real
  local slug="$1" rama="$2" graf="$3"
  curl -s -o /dev/null -w '%{http_code}' --max-time 20 \
    "https://raw.githubusercontent.com/${slug}/${rama}/${graf}"
}

# ---------- CONTROLES, por la MISMA funcion `sonda`, ANTES de cualquier dato ----------
echo "=== CONTROLES DE 142-P1 (misma ruta de codigo que el barrido) ==="
c1=$(sonda "public-transport/transitous" "main" "REUSE.toml")
c2=$(sonda "public-transport/transitous" "main" "LICENSES/MIT.txt")
c3=$(sonda "odoo/odoo" "master" "LICENSE")
c4=$(sonda "MobilityData/gbfs" "master" "LICENSE")
n1=$(sonda "public-transport/transitous" "main" "LICENSES/NO-EXISTE-142.txt")
n2=$(sonda "gmilano/no-existe-142-xyz" "main" "REUSE.toml")
echo "POS1 transitous@main/REUSE.toml      = $c1   (esperado 200 — el caso que midio la 141)"
echo "POS2 transitous@main/LICENSES/MIT.txt= $c2   (esperado 200)"
echo "POS3 odoo/odoo@master/LICENSE        = $c3   (esperado 200)"
echo "POS4 MobilityData/gbfs@master/LICENSE= $c4   (esperado 200)"
echo "NEG1 transitous grafia inventada     = $n1   (esperado 404)"
echo "NEG2 repo inventado                  = $n2   (esperado 404)"
ok=0
[ "$c1" = 200 ] && ok=$((ok+1)); [ "$c2" = 200 ] && ok=$((ok+1))
[ "$c3" = 200 ] && ok=$((ok+1)); [ "$c4" = 200 ] && ok=$((ok+1))
[ "$n1" = 404 ] && ok=$((ok+1)); [ "$n2" = 404 ] && ok=$((ok+1))
echo "CONTROLES: $ok/6"
if [ "$ok" -ne 6 ]; then echo "🔴 CONTROLES NO PASAN — no se publica numero"; fi
echo

# ---------- poblacion ----------
python3 -I -c "
import json,sys
pob=json.load(open('$POB'))['lista']
ramas={}
for ln in open('$RAMAS',encoding='utf-8'):
    p=ln.rstrip('\n').split('\t')
    if len(p)>=2: ramas[p[0]]=p[1]
for s in pob:
    print(s+'\t'+ramas.get(s,'?'))
" > "$AQUI/poblacion_ramas142.tsv"
echo "poblacion: $(wc -l < "$AQUI/poblacion_ramas142.tsv") slugs"

: > "$AQUI/hits142.tsv"
: > "$AQUI/barrido142.log"
sondas=0
while IFS=$'\t' read -r slug rama; do
  [ "$rama" = "NOEXISTE" ] && { echo -e "$slug\tNOEXISTE\t-\tSALTADO" >> "$AQUI/barrido142.log"; continue; }
  if [ "$rama" = "?" ]; then
    rama=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null | sed -n 's#^ref: refs/heads/\([^\t]*\).*#\1#p')
    [ -z "$rama" ] && { echo -e "$slug\tNORESUELVE\t-\tSALTADO" >> "$AQUI/barrido142.log"; continue; }
  fi
  for g in "${GRAFIAS[@]}"; do
    cod=$(sonda "$slug" "$rama" "$g")
    sondas=$((sondas+1))
    echo -e "$slug\t$rama\t$g\t$cod" >> "$AQUI/barrido142.log"
    [ "$cod" = "200" ] && echo -e "$slug\t$rama\t$g" >> "$AQUI/hits142.tsv"
  done
done < "$AQUI/poblacion_ramas142.tsv"

echo "SONDAS CORRIDAS: $sondas"
echo "=== 200 (grafia x repo) ==="
cat "$AQUI/hits142.tsv"
echo "=== REPOS DISTINTOS CON AL MENOS UN 200 ==="
cut -f1 "$AQUI/hits142.tsv" | sort -u | tee "$AQUI/repos_con_reuse142.txt" | wc -l
