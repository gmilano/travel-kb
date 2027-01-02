#!/usr/bin/env bash
# 197-D4: `git ls-remote URL HEAD` casa CUALQUIER ref que TERMINE en HEAD.
# odoo/odoo publica refs/remotes/dev/HEAD y refs/remotes/odoo-dev/HEAD => 3 lineas.
# Este es EL canal que la KB adopto porque `gh api repos/{slug}` da 403, y es el que
# decide RENOMBRADO vs HOMONIMO comparando HEADs.  Cuantos instrumentos lo recortan?
cd "$(git rev-parse --show-toplevel)" || exit 1
echo "instrumentos que usan git ls-remote:"
tot=0; mal=0
for f in $(grep -rl 'ls-remote' compose/code/ --include='*.sh' --include='*.py' 2>/dev/null | sort); do
  tot=$((tot+1))
  if grep -E 'ls-remote' "$f" | grep -qE 'head -1|NR==1|\[0\]|awk .NR==1'; then
    printf '  ✅ GUARDADO   %s\n' "$f"
  else
    mal=$((mal+1)); printf '  🔴 SIN GUARDA %s\n' "$f"
    grep -nE 'ls-remote' "$f" | head -1 | sed 's/^/        /' | cut -c1-120
  fi
done
echo
echo "total instrumentos con ls-remote : $tot"
echo "SIN guarda de primera linea      : $mal"
echo "FIN"
