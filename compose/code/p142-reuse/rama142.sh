#!/usr/bin/env bash
# `142-P6` — ¿caduca una tabla de ramas? Re-resuelve HOY la rama por defecto de los 236 slugs
# del censo que `ramas_1742.tsv` ya traía y la compara con lo que la 139 registró.
# 🔴 `git ls-remote` SIN TUBERÍA para el código de salida (141: una tubería lo descarta).
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
RAMAS="$AQUI/../p139-recorte/ramas_1742.tsv"

resuelve() {  # slug -> rama por defecto HOY, o NOEXISTE
  local slug="$1" out
  out=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null)
  local rc=$?                                  # SIN tubería: el rc es de git
  if [ $rc -ne 0 ] || [ -z "$out" ]; then echo "NOEXISTE"; return; fi
  printf '%s\n' "$out" | sed -n 's#^ref: refs/heads/\([^[:space:]]*\).*#\1#p' | head -1
}

echo "=== CONTROLES DE 142-P6 (misma función resuelve) ==="
echo "POS1 odoo/odoo                -> $(resuelve odoo/odoo)                  (esperado 20.0)"
echo "POS2 public-transport/transitous -> $(resuelve public-transport/transitous)  (esperado main)"
echo "NEG1 gmilano/no-existe-142-p6 -> $(resuelve gmilano/no-existe-142-p6)   (esperado NOEXISTE)"
echo "NEG2 fictional-org/nada-142   -> $(resuelve fictional-org/nada-142)     (esperado NOEXISTE)"
echo

: > "$AQUI/rama142.tsv"
python3 -I -c "
import json
pob=set(json.load(open('$AQUI/censo142.json'))['lista'])
for ln in open('$RAMAS',encoding='utf-8'):
    p=ln.rstrip('\n').split('\t')
    if len(p)>=2 and p[0] in pob: print(p[0]+'\t'+p[1])
" > "$AQUI/entrada_rama142.tsv"
echo "poblacion con rama registrada por la 139: $(wc -l < "$AQUI/entrada_rama142.tsv")"

n=0; cambios=0
while IFS=$'\t' read -r slug reg; do
  hoy=$(resuelve "$slug")
  n=$((n+1))
  if [ "$hoy" != "$reg" ]; then
    cambios=$((cambios+1))
    echo -e "$slug\t$reg\t$hoy\tCAMBIA" >> "$AQUI/rama142.tsv"
  else
    echo -e "$slug\t$reg\t$hoy\tIGUAL" >> "$AQUI/rama142.tsv"
  fi
done < "$AQUI/entrada_rama142.tsv"

echo "RESUELTOS: $n"
echo "=== CAMBIAN RESPECTO DE LO QUE REGISTRO LA 139 ==="
grep -P '\tCAMBIA$' "$AQUI/rama142.tsv" || echo "(ninguno)"
echo "TOTAL QUE CAMBIAN: $(grep -cP '\tCAMBIA$' "$AQUI/rama142.tsv")"
