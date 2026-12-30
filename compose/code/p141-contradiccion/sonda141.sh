#!/usr/bin/env bash
# `141-P3` -- 5 grafias NUEVAS de fichero de RECORTE sobre los 1742 repos de `ramas_1742.tsv`,
# cada uno en LA RAMA QUE ESE FICHERO LE RESOLVIO (no `main` por defecto).
# `curl -sI` NO se usa: devuelve 200 para toda URL (medido 3 pasadas seguidas).
R="$(cd "$(dirname "$0")/../../.." && pwd)"
T="$R/compose/code/p139-recorte/ramas_1742.tsv"
OUT="$R/compose/code/p141-contradiccion/recorte141.tsv"
: > "$OUT"
probe(){
  slug="$1"; rama="$2"; graf="$3"
  [ "$rama" = "NOEXISTE" ] && return
  u="https://raw.githubusercontent.com/$slug/$rama/$graf"
  c=$(curl -s -o /tmp/b141.$$ -w '%{http_code}' --max-time 20 "$u")
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$rama" "$graf" "$c" "$(wc -c < /tmp/b141.$$ 2>/dev/null || echo 0)" >> "$OUT"
  rm -f /tmp/b141.$$
}
export -f probe; export OUT
for g in "LICENSE-COMMERCIAL.md" "COMMERCIAL-LICENSE" "ENTERPRISE.md" "EULA.md" "LICENSE.commercial"; do
  awk -F'\t' -v G="$g" '{print $1"\t"$2"\t"G}' "$T"
done | xargs -P 24 -I{} bash -c 'IFS=$'"'"'\t'"'"' read -r a b c <<< "{}"; probe "$a" "$b" "$c"'
echo "SONDA 141 TERMINADA: $(wc -l < "$OUT") sondas"
