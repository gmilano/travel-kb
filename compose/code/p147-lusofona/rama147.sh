#!/usr/bin/env bash
# Receta P146-1: resolver la rama por defecto REAL antes de barrer grafias.
# Un cero sin rama resuelta es indistinguible de una ausencia (145-D8).
while IFS=$'\t' read -r n slug; do
  [ -z "$slug" ] && continue
  r=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null \
      | awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}')
  [ -z "$r" ] && r="SIN_RESOLVER"
  printf '%s\t%s\n' "$slug" "$r"
done
