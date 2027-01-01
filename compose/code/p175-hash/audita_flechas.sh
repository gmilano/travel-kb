#!/usr/bin/env bash
# pasada 175 -- 175-P5. Tres canales por par: ls-remote en los dos extremos,
# raw de la rama RESUELTA, y hash del cuerpo. Receta P174-2.
set -u
cd "$(dirname "$0")" || exit 1
rama() { git ls-remote --symref "https://github.com/$1" HEAD 2>/dev/null | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}'; }
vivo() { git ls-remote "https://github.com/$1" HEAD >/dev/null 2>&1 && echo SI || echo NO; }
cuerpo() { # $1=slug $2=rama -> "bytes hash"
  local b h t
  for f in README.md readme.md README.rst README; do
    t=$(curl -s --max-time 25 "https://raw.githubusercontent.com/$1/$2/$f")
    if [ -n "$t" ] && ! printf '%s' "$t" | head -c 40 | grep -q '^404'; then
      b=$(printf '%s' "$t" | wc -c); h=$(printf '%s' "$t" | sha256sum | cut -c1-12)
      echo "$b $h"; return
    fi
  done
  echo "0 -"
}
printf 'izq\tder\tizq_vivo\tder_vivo\tizq_rama\tder_rama\tizq_bytes\tizq_hash\tder_bytes\tder_hash\tveredicto\n'
while IFS=$'\t' read -r A B; do
  va=$(vivo "$A"); vb=$(vivo "$B")
  ra=""; rb=""; ca="0 -"; cb="0 -"
  [ "$va" = SI ] && ra=$(rama "$A") && ca=$(cuerpo "$A" "${ra:-main}")
  [ "$vb" = SI ] && rb=$(rama "$B") && cb=$(cuerpo "$B" "${rb:-main}")
  ab=$(echo "$ca" | cut -d' ' -f1); ah=$(echo "$ca" | cut -d' ' -f2)
  bb=$(echo "$cb" | cut -d' ' -f1); bh=$(echo "$cb" | cut -d' ' -f2)
  if [ "$va" = NO ] || [ "$vb" = NO ]; then v="UN_SOLO_HEAD(no cuenta)"
  elif [ "$ah" = "-" ] || [ "$bh" = "-" ]; then v="SIN_CUERPO"
  elif [ "$ah" = "$bh" ]; then v="RENOMBRE(cuerpo identico)"
  else v="DOS_VIVOS_CUERPO_DISTINTO"; fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$A" "$B" "$va" "$vb" "${ra:--}" "${rb:--}" "$ab" "$ah" "$bb" "$bh" "$v"
done < ../p175-flechas/pares_auditar.tsv
