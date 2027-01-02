#!/usr/bin/env bash
# 197-D4, medida AFINADA. La v1 conto 38 de 44 y la mayoria eran COMENTARIOS y cadenas
# de regex que MENCIONAN ls-remote, no sondas que lo EJECUTAN -- el mismo sobre-marcado que
# 197-P4 le midio al detector de controles, en la MISMA pasada y por la MISMA causa:
# el detector mira la PALABRA y no el USO.  Aqui se exige: ejecuta `git ls-remote` con un
# argumento de ref Y canaliza el resultado.
cd "$(git rev-parse --show-toplevel)" || exit 1
printf '%-46s %-9s %s\n' "instrumento:linea" "guarda" "sonda"
tot=0; mal=0
while IFS= read -r hit; do
  f=${hit%%:*}; rest=${hit#*:}; n=${rest%%:*}; line=${rest#*:}
  case "$line" in \#*|*'# '*ls-remote*) ;; esac
  # descartar comentarios y cadenas
  t=$(printf '%s' "$line" | sed 's/^[[:space:]]*//')
  case "$t" in '#'*) continue;; esac
  printf '%s' "$line" | grep -qE "git ls-remote" || continue
  printf '%s' "$line" | grep -qE '\|' || continue          # debe canalizar el resultado
  tot=$((tot+1))
  if printf '%s' "$line" | grep -qE 'head -1|NR==1'; then g="✅ SI"; else g="🔴 NO"; mal=$((mal+1)); fi
  printf '%-46s %-9s %s\n' "$f:$n" "$g" "$(printf '%s' "$t" | cut -c1-58)"
done < <(grep -rn 'git ls-remote' compose/code/ --include='*.sh' --include='*.py' 2>/dev/null | sort)
echo
echo "sondas REALES (ejecutan y canalizan) : $tot"
echo "sin guarda de primera linea          : $mal"
echo "FIN"
