#!/bin/bash
# pasada 191 -- 191-P2 (poblacion re-medida, mismo comando): POBLACION de slugs publicados como SIN CONCESION.
# 189-D2 / Patron 479: la poblacion se reproduce con SU comando. Este es el comando.
KB=${KB:-/home/user/travel-kb}
cd "$KB"
grep -hoiE '\| \[`?([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)`?\]\(https://github\.com/[^)]+\)[^|]*\|[^|]*(sin licencia|sin concesi|NINGUNA|no concede)' \
  agents/top.md repos/foundations.md verticals/solutions.md repos/trending.md agents/trending.md 2>/dev/null \
  | grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's|github.com/||' | sort -u
