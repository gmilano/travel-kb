#!/usr/bin/env bash
# Lector de familia v2 (148-D2 + 148-D3). Cambia el MODO DE COINCIDENCIA, no el vocabulario.
# Reglas que lo distinguen de v1, cada una comprada con un fallo medido en esta pasada:
#  R1 NOMBRE DESPLEGADO ANTES QUE ABREVIATURA: el cuerpo de la GPL-2.0 no contiene el token `GPL`
#     (0 veces con frontera) y si contiene `proprietary` DOS veces, hablando de su ENEMIGO. (148-D3)
#  R2 REGION DE TITULO para las familias GNU, y la VERSION se lee ahi. (heredado de 111-D2/111-D3)
#  R3 FRONTERA DE PALABRA SIEMPRE: `PERMITTED` contiene `MIT` y la jerga legal va en MAYUSCULAS. (148-D2)
#  R4 `Proprietary` NUNCA es palabra-llave de familia: solo clasifica si hay una frase de NO-CONCESION.
#  R5 familias source-available y no inglesas en el vocabulario, por nombre desplegado.
set -uo pipefail
fam_of() {
  f="$1"; t=$(head -4 "$f")
  # R2 + R1: GNU por nombre desplegado, en la region de titulo, con su version
  if grep -qiF 'Affero General Public License' <<<"$t"; then echo "AGPL"; return; fi
  if grep -qiF 'Lesser General Public License' <<<"$t"; then echo "LGPL"; return; fi
  if grep -qiF 'General Public License' <<<"$t"; then
    grep -qF 'Version 3' <<<"$t" && { echo "GPL-3.0"; return; }
    grep -qF 'Version 2' <<<"$t" && { echo "GPL-2.0"; return; }
    echo "GPL"; return
  fi
  # R5: nombres desplegados de familias enteras (incluidas source-available)
  for n in 'PolyForm Noncommercial' 'PolyForm' 'Business Source License' 'Elastic License' \
           'Sustainable Use License' 'Server Side Public License' 'Creative Commons' \
           'Open Database License' 'European Union Public Licence' 'Mozilla Public License' \
           'Apache License' 'BSD 3-Clause' 'BSD 2-Clause' 'MIT License' 'The Unlicense' \
           'ISC License' 'Open Software License' 'Academic Free License'; do
    grep -qiF -- "$n" "$f" && { echo "$n"; return; }
  done
  # R3: abreviaturas, SIEMPRE con frontera de palabra
  for a in CC0 CC-BY ODbL EUPL AGPL LGPL GPL MPL BSD ISC MIT BSL; do
    grep -qwF -- "$a" "$f" && { echo "$a (por abreviatura)"; return; }
  done
  # R4: no-concesion explicita, en ingles / portugues / castellano
  for p in 'No permission is granted' 'not granted' 'All rights reserved' \
           'Todos os direitos reservados' 'Todos los derechos reservados' \
           'Nao e concedida permissao' 'No se concede permiso'; do
    grep -qiF -- "$p" "$f" && { echo "SIN-CONCESION (reservados)"; return; }
  done
  echo "SIN_FAMILIA"
}
probe() {
  slug="$1"; br="$2"
  for sp in LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.md LICENSE-MIT license license.md; do
    tmp=$(mktemp)
    c=$(curl -s -o "$tmp" -w '%{http_code}' --max-time 25 "https://raw.githubusercontent.com/$slug/$br/$sp")
    if [ "$c" = "200" ] && [ "$(wc -c <"$tmp"|tr -d ' ')" -ge 200 ]; then
      printf '%s\t%s\t%s\t%s\n' "$slug" "$sp" "$(wc -c <"$tmp"|tr -d ' ')" "$(fam_of "$tmp")"
      rm -f "$tmp"; return
    fi; rm -f "$tmp"
  done
  printf '%s\t-\t0\tNINGUNA\n' "$slug"
}
export -f fam_of probe
{ awk -F'\t' '$3=="GRANT"{print $1"\t"$2}' concesion148.tsv
  printf 'raabesmps/mes-certo\tmain\n1sdv/TripStar\tmain\nmater1996/travel-planning\tmain\nalibaba-flyai/flyai-skill\tmain\napache/ofbiz-framework\ttrunk\n'
} | tr '\t' ' ' | xargs -P 8 -n 2 bash -c 'probe "$0" "$1"' > familias_v2_148.tsv
sort -o familias_v2_148.tsv familias_v2_148.tsv
echo "=== familias v2 ==="; awk -F'\t' '{c[$4]++} END{for(k in c) print c[k]"\t"k}' familias_v2_148.tsv | sort -nr
echo; echo "=== los casos que v1 fallo ==="
grep -E '^(oriongroh-groh|1sdv|mater1996|raabesmps|gregori|apache)' familias_v2_148.tsv
