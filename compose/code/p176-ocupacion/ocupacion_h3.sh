#!/usr/bin/env bash
# pasada 176 -- 176-P1. Ocupacion de la serie "### N." de intel/trends.md.
# Solo cuenta encabezados H3 que empiezan por un ENTERO seguido de punto.
set -u
cd "$(dirname "$0")/../../.." || exit 1
grep -nE '^### [0-9]+\.' intel/trends.md \
  | sed -E 's/^([0-9]+):### ([0-9]+)\..*/\2\t\1/' \
  | sort -n -k1,1 -k2,2n
