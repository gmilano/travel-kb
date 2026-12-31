#!/usr/bin/env bash
# `143-P2` / `143-P3` / `143-P6` -- nominacion 1 de la 142: FECHAR las celdas de ausencia.
# El codigo HTTP real se lee con `curl -s -o /dev/null -w '%{http_code}'`.
# NUNCA con `curl -sI` -- `143-P6` mide por que, con los dos comandos uno al lado del otro.
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
POB="$AQUI/../p142-reuse/poblacion_ramas142.tsv"

# --- las 5 grafias canonicas de la nominacion (compose/pasada128_candidatos.py:18) ---
CINCO=( "LICENSE" "LICENSE.md" "LICENSE.txt" "COPYING" "LICENCE" )
# --- las 11 restantes de BASE (compose/pasada115_lector_concesion.py:52) ---
ONCE=( "LICENCE.md" "COPYING.txt" "license" "license.md" "license.txt" "licence"
       "LICENSE-MIT" "LICENSE-APACHE" "MIT-LICENSE" "UNLICENSE" "LICENSE.rst" )

sonda() {  # slug rama grafia -> "codigo bytes"
  curl -s -o /dev/null -w '%{http_code} %{size_download}' --max-time 25 \
    "https://raw.githubusercontent.com/$1/$2/$3" 2>/dev/null
}
export -f sonda

# ================= `143-P6`: los DOS comandos sobre LA MISMA URL 404 =================
URL404="https://raw.githubusercontent.com/public-transport/transitous/main/NO-EXISTE-143.txt"
echo "=== \`143-P6\` -- el comando que el prompt manda usar, sobre UNA URL 404 COMPROBADA ==="
echo "URL: $URL404"
echo "--- \`curl -s -o /dev/null -w '%{http_code}'\` (el que usa esta KB) ---"
real=$(curl -s -o /dev/null -w '%{http_code}' --max-time 25 "$URL404")
echo "    codigo = $real   (esperado 404)"
echo "--- \`curl -sI\` (el que manda el prompt) -- PRIMERA LINEA ---"
si_out=$(curl -sI --max-time 25 "$URL404" 2>&1 | head -1)
echo "    primera linea = ${si_out:-<vacia>}"
echo "--- \`curl -sI\` codigo que reporta curl mismo ---"
si_code=$(curl -sI -o /dev/null -w '%{http_code}' --max-time 25 "$URL404" 2>&1)
echo "    %{http_code} con -I = ${si_code:-<vacio>}"
echo

# ================= CONTROLES de `143-P2`, misma funcion `sonda` =================
echo "=== CONTROLES DE 143-P2 (misma ruta de codigo que el barrido) ==="
p1=$(sonda "odoo/odoo" "master" "LICENSE")
p2=$(sonda "MobilityData/gbfs" "master" "LICENSE")
p3=$(sonda "public-transport/transitous" "main" "LICENSES/MIT.txt")
n1=$(sonda "public-transport/transitous" "main" "NO-EXISTE-143.txt")
n2=$(sonda "gmilano/no-existe-143-xyz" "main" "LICENSE")
echo "POS1 odoo/odoo@master/LICENSE             = $p1  (esperado 200)"
echo "POS2 MobilityData/gbfs@master/LICENSE     = $p2  (esperado 200)"
echo "POS3 transitous@main/LICENSES/MIT.txt     = $p3  (esperado 200)"
echo "NEG1 transitous@main/NO-EXISTE-143.txt    = $n1  (esperado 404)"
echo "NEG2 repo inventado @main/LICENSE         = $n2  (esperado 404)"
ok=0
[ "${p1%% *}" = 200 ] && ok=$((ok+1)); [ "${p2%% *}" = 200 ] && ok=$((ok+1))
[ "${p3%% *}" = 200 ] && ok=$((ok+1)); [ "${n1%% *}" = 404 ] && ok=$((ok+1))
[ "${n2%% *}" = 404 ] && ok=$((ok+1))
echo "CONTROLES: $ok/5"
if [ "$ok" -ne 5 ]; then echo "🔴 CONTROLES NO PASAN -- NO SE PUBLICA NUMERO (regla del sobre)"; exit 1; fi
echo

# ================= `143-P2`: las 5 grafias sobre la rama REGISTRADA =================
echo "=== \`143-P2\` -- 238 slugs x 5 grafias canonicas sobre su rama registrada ==="
: > "$AQUI/p2_tareas.tsv"
while IFS=$'\t' read -r slug rama; do
  [ -z "${slug:-}" ] && continue
  [ "$rama" = "NOEXISTE" ] && continue
  [ "$rama" = "?" ] && rama="main"
  for g in "${CINCO[@]}"; do printf '%s\t%s\t%s\n' "$slug" "$rama" "$g" >> "$AQUI/p2_tareas.tsv"; done
done < "$POB"
echo "tareas P2: $(wc -l < "$AQUI/p2_tareas.tsv")"

run_lote() {  # lee TSV por stdin, escribe TSV con el codigo
  awk -F'\t' '{print $1"\t"$2"\t"$3}' | \
  xargs -P 12 -d '\n' -I{} bash -c '
    IFS=$"\t" read -r s r g <<< "{}"
    out=$(sonda "$s" "$r" "$g")
    printf "%s\t%s\t%s\t%s\t%s\n" "$s" "$r" "$g" "${out%% *}" "${out##* }"
  '
}
export -f run_lote
run_lote < "$AQUI/p2_tareas.tsv" > "$AQUI/p2_barrido.tsv"
echo "sondas P2 corridas: $(wc -l < "$AQUI/p2_barrido.tsv")"
awk -F'\t' '$4=="200" && $5+0>0' "$AQUI/p2_barrido.tsv" > "$AQUI/p2_hits.tsv"
cut -f1 "$AQUI/p2_hits.tsv" | sort -u > "$AQUI/p2_repos.txt"
echo "=== REPOS CON >=1 DE LAS 5 GRAFIAS EN 200 Y CUERPO NO VACIO: $(wc -l < "$AQUI/p2_repos.txt") ==="
cat "$AQUI/p2_repos.txt"
