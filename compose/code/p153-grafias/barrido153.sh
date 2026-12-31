#!/usr/bin/env bash
# 153-P1 + 153-P2 + 153-P3 + 153-P6 (controles EN LA MISMA CORRIDA, 143-D2).
#
# Grafias: las 15 de Patron 343 MAS la 16 (license.txt) y la 17 (licence.txt) -> 153-P1.
# Rama: default_branch que la API devuelve gratis, NO adivinada -> 153-P2.
# 422: TRIPLE lectura y validacion por FORMA DE SLUG, no por [ -n "$api" ] -> 153-P3 / 152-D3.
# curl con -o/-w, nunca -sI (Patron 305). Ningun '&&' cuelga de un grep -c (89-D1 / 152-D9).
set -u
cd "$(dirname "$0")" || exit 1

G15="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt License License.md license license.md LICENSE-MIT MIT-LICENSE Licence NOTICE"
G_NUEVAS="license.txt licence.txt"

POB="${1:-muestra153.txt}"
OUT_API="api153.tsv"; OUT_SONDA="sondas153.tsv"; OUT_RES="resultado153.tsv"
: > "$OUT_API"; : > "$OUT_SONDA"; : > "$OUT_RES"

# --- canal 1: search/repositories, TRIPLE lectura, validado por FORMA ---
api_lee() {  # $1=slug -> imprime "full_name\tdefault_branch\tstars\tpushed_at\tspdx" o vacio
  local s="$1" r
  r=$(gh api -X GET search/repositories -f q="repo:$s" \
      --jq '.items[0] | [.full_name, .default_branch, (.stargazers_count|tostring), .pushed_at, (.license.spdx_id // "SIN_SPDX")] | @tsv' 2>/dev/null)
  # 152-D3: el JSON de error sale por STDOUT. Validar por FORMA de slug en el primer campo.
  printf '%s' "$r" | grep -qE '^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+	' || return 1
  printf '%s' "$r"
}

api_triple() { # $1=slug -> imprime linea + nro de lectura que acerto, o "" y intentos=3
  local s="$1" i out
  for i in 1 2 3; do
    out=$(api_lee "$s") && { printf '%s\t%s' "$out" "$i"; return 0; }
    sleep 2
  done
  return 1
}

sonda() { # $1=slug $2=rama $3=grafia -> imprime codigo; cachea si 200
  local s="$1" br="$2" g="$3" code sz dest
  code=$(curl -s -o "/tmp/c153_$$" -w '%{http_code}' \
         "https://raw.githubusercontent.com/$s/$br/$g" 2>/dev/null)
  printf '%s\t%s\t%s\t%s\n' "$s" "$br" "$g" "$code" >> "$OUT_SONDA"
  if [ "$code" = "200" ]; then
    sz=$(wc -c < "/tmp/c153_$$")
    dest="cuerpos153/$(printf '%s' "$s" | tr '/' '_')__${br}__${g}"
    cp "/tmp/c153_$$" "$dest"
    printf '%s' "$sz"
    return 0
  fi
  printf ''
  return 1
}

n=0
while IFS= read -r slug; do
  [ -z "$slug" ] && continue
  n=$((n+1))
  linea=$(api_triple "$slug") || linea=""
  if [ -z "$linea" ]; then
    printf '%s\tNO_INDEXADO\t\t\t\t3\n' "$slug" >> "$OUT_API"
    printf '%s\tNO_INDEXADO\t-\t-\t-\t-\t-\t-\n' "$slug" >> "$OUT_RES"
    echo "[$n] $slug -> NO_INDEXADO tras 3 lecturas"
    continue
  fi
  full=$(printf '%s' "$linea" | cut -f1); rama=$(printf '%s' "$linea" | cut -f2)
  stars=$(printf '%s' "$linea" | cut -f3); push=$(printf '%s' "$linea" | cut -f4)
  spdx=$(printf '%s' "$linea" | cut -f5); lect=$(printf '%s' "$linea" | cut -f6)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$full" "$rama" "$stars" "$push" "$spdx" "$lect" >> "$OUT_API"

  # --- 153-P1: las 15 primero, EN ORDEN; solo si TODAS dan 404 se prueban la 16 y la 17 ---
  hit=""; hit_g=""; clase15="AUSENTE_EN_15"
  for g in $G15; do
    sz=$(sonda "$slug" "$rama" "$g") && { hit="$sz"; hit_g="$g"; clase15="PRESENTE_EN_15"; break; }
  done
  nueva=""
  if [ "$clase15" = "AUSENTE_EN_15" ]; then
    for g in $G_NUEVAS; do
      sz=$(sonda "$slug" "$rama" "$g") && { hit="$sz"; hit_g="$g"; nueva="GRAFIA_NUEVA"; break; }
    done
  fi

  # --- 153-P2(b): si la rama por defecto NO es main/master y hubo cuerpo, probar esa MISMA grafia
  #     en main y en master. Si ahi da 404, el cuerpo SOLO vive en la rama por defecto.
  solo_rama=""
  if [ -n "$hit_g" ] && [ "$rama" != "main" ] && [ "$rama" != "master" ]; then
    cm=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/main/$hit_g")
    cM=$(curl -s -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/master/$hit_g")
    printf '%s\tmain\t%s\t%s\n' "$slug" "$hit_g" "$cm" >> "$OUT_SONDA"
    printf '%s\tmaster\t%s\t%s\n' "$slug" "$hit_g" "$cM" >> "$OUT_SONDA"
    if [ "$cm" != "200" ] && [ "$cM" != "200" ]; then solo_rama="SOLO_EN_DEFAULT"; fi
  fi

  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$slug" "$full" "$rama" "$spdx" "${hit_g:--}" "${hit:--}" "${nueva:-${clase15}}" "${solo_rama:--}" >> "$OUT_RES"
  echo "[$n] $slug rama=$rama grafia=${hit_g:-NINGUNA} ${nueva}${solo_rama:+ $solo_rama}"
done < "$POB"
rm -f "/tmp/c153_$$"
echo "FIN n=$n"
