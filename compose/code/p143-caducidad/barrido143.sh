#!/usr/bin/env bash
# `143-P2` / `143-P3` -- barrido de concesion sobre los 238, con los CONTROLES DENTRO DEL LOTE.
# `143-D3`: la version anterior paso 5/5 controles mientras las 1.180 sondas leian basura, porque
# los controles corrian por `sonda` DIRECTA y el lote corria por `xargs` con `IFS=$"\t"`, que en
# bash es sintaxis de TRADUCCION y partio por la letra `t`. Un control solo es control si
# atraviesa LA MISMA RUTA que produce el numero: aqui los controles van COMO FILAS DEL LOTE.
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"

sonda1() {  # "slug rama grafia" separados por ESPACIO -- ningun slug/rama/grafia lleva espacios
  local s="$1" r="$2" g="$3"
  local out
  out=$(curl -s -o /dev/null -w '%{http_code} %{size_download}' --max-time 25 \
        "https://raw.githubusercontent.com/$s/$r/$g" 2>/dev/null)
  printf '%s %s %s %s\n' "$s" "$r" "$g" "${out:-000 0}"
}
export -f sonda1

lote() { xargs -P 12 -n 3 bash -c 'sonda1 "$0" "$1" "$2"'; }
export -f lote

# ---------- CONTROLES COMO FILAS DEL LOTE (misma ruta exacta que el barrido) ----------
echo "=== CONTROLES DE 143-P2, CORRIDOS COMO FILAS DEL LOTE ==="
cat > "$AQUI/ctl.txt" <<'CTL'
odoo/odoo master LICENSE
MobilityData/gbfs master LICENSE
GIScience/openrouteservice main LICENSE
public-transport/transitous main NO-EXISTE-143.txt
gmilano/no-existe-143-xyz main LICENSE
CTL
tr '\n' ' ' < "$AQUI/ctl.txt" | lote | tee "$AQUI/ctl_res.txt"
ok=$(awk '$1=="odoo/odoo"&&$4=="200"{a=1}
          $1=="MobilityData/gbfs"&&$4=="200"{b=1}
          $1=="GIScience/openrouteservice"&&$4=="200"{c=1}
          $3=="NO-EXISTE-143.txt"&&$4=="404"{d=1}
          $1=="gmilano/no-existe-143-xyz"&&$4=="404"{e=1}
          END{print a+b+c+d+e+0}' "$AQUI/ctl_res.txt")
echo "CONTROLES (3 POS + 2 NEG, por la ruta del lote): $ok/5"
# guarda: ningun 000 admitido, y los campos deben llegar ENTEROS
ceros=$(awk '$4=="000"' "$AQUI/ctl_res.txt" | wc -l)
campos=$(awk 'NF!=5' "$AQUI/ctl_res.txt" | wc -l)
echo "guarda: filas con codigo 000 = $ceros (esperado 0) · filas con NF!=5 = $campos (esperado 0)"
if [ "$ok" -ne 5 ] || [ "$ceros" -ne 0 ] || [ "$campos" -ne 0 ]; then
  echo "🔴 CONTROLES O GUARDAS NO PASAN -- NO SE PUBLICA NUMERO"; exit 1
fi
echo

CINCO="LICENSE LICENSE.md LICENSE.txt COPYING LICENCE"
ONCE="LICENCE.md COPYING.txt license license.md license.txt licence LICENSE-MIT LICENSE-APACHE MIT-LICENSE UNLICENSE LICENSE.rst"

# ---------- `143-P2`: las 5 grafias sobre la rama REGISTRADA ----------
awk -F'\t' 'NF>=2 && $2!="NOEXISTE" {r=($2=="?")?"main":$2; print $1, r}' \
    "$AQUI/../p142-reuse/poblacion_ramas142.tsv" > "$AQUI/pob143.txt"
echo "poblacion: $(wc -l < "$AQUI/pob143.txt") slugs (de 238; se saltan los NOEXISTE)"
awk -v G="$CINCO" '{n=split(G,a," "); for(i=1;i<=n;i++) print $1, $2, a[i]}' \
    "$AQUI/pob143.txt" > "$AQUI/p2_tareas.txt"
echo "tareas P2: $(wc -l < "$AQUI/p2_tareas.txt")"
tr '\n' ' ' < "$AQUI/p2_tareas.txt" | lote > "$AQUI/p2_barrido.txt"
echo "sondas P2: $(wc -l < "$AQUI/p2_barrido.txt")"
echo "--- reparto de codigos P2 ---"; awk '{print $4}' "$AQUI/p2_barrido.txt" | sort | uniq -c | sort -rn
awk '$4=="200" && $5+0>0' "$AQUI/p2_barrido.txt" > "$AQUI/p2_hits.txt"
awk '{print $1}' "$AQUI/p2_hits.txt" | sort -u > "$AQUI/p2_repos.txt"
echo
echo "=== \`143-P2\` MEDIDO: $(wc -l < "$AQUI/p2_repos.txt") de 238 con >=1 de las 5 grafias en 200 y cuerpo no vacio ==="
echo "    (sellado: 18 · ACIERTO [8,40] · REFUTADA [0,7] y [41,238])"
cat "$AQUI/p2_hits.txt"

# ---------- `143-P3`: cuanto SUBCUENTAN las 5 grafias ----------
# Para cada slug con 0/5: las 11 grafias restantes de BASE en su rama registrada,
# + las 16 completas en la(s) rama(s) alternativa(s) de {main,master}.
P3() {
AQUI="$(cd "$(dirname "$0")" && pwd)"
CINCO="LICENSE LICENSE.md LICENSE.txt COPYING LICENCE"
ONCE="LICENCE.md COPYING.txt license license.md license.txt licence LICENSE-MIT LICENSE-APACHE MIT-LICENSE UNLICENSE LICENSE.rst"
awk 'NR==FNR{hit[$1]=1;next} !($1 in hit)' "$AQUI/p2_repos.txt" "$AQUI/pob143.txt" > "$AQUI/p3_cero.txt"
echo "slugs con 0 de 5: $(wc -l < "$AQUI/p3_cero.txt")"
awk -v O="$ONCE" -v C="$CINCO" '{
  slug=$1; r=$2;
  n=split(O,a," "); for(i=1;i<=n;i++) print slug, r, a[i];          # 11 nombres, rama registrada
  split("main master", br, " ");
  for(k=1;k<=2;k++) if (br[k]!=r) {
    m=split(C,c," "); for(i=1;i<=m;i++) print slug, br[k], c[i];    # 5 canonicas, rama alterna
    for(i=1;i<=n;i++) print slug, br[k], a[i];                      # 11 restantes, rama alterna
  }
}' "$AQUI/p3_cero.txt" > "$AQUI/p3_tareas.txt"
echo "tareas P3: $(wc -l < "$AQUI/p3_tareas.txt")"
tr '\n' ' ' < "$AQUI/p3_tareas.txt" | lote > "$AQUI/p3_barrido.txt"
echo "sondas P3: $(wc -l < "$AQUI/p3_barrido.txt")"
echo "--- reparto de codigos P3 ---"; awk '{print $4}' "$AQUI/p3_barrido.txt" | sort | uniq -c | sort -rn
awk '$4=="200" && $5+0>0' "$AQUI/p3_barrido.txt" > "$AQUI/p3_hits.txt"
awk '{print $1}' "$AQUI/p3_hits.txt" | sort -u > "$AQUI/p3_repos.txt"
echo
echo "=== \`143-P3\` MEDIDO: $(wc -l < "$AQUI/p3_repos.txt") slugs ADICIONALES que las 5 grafias no ven ==="
echo "    (sellado: 5 · ACIERTO [2,15] · REFUTADA [0,1] y [16,238])"
cat "$AQUI/p3_hits.txt"
}
