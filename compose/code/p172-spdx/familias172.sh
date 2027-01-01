#!/usr/bin/env bash
# Fetch the primary grant file and report EVERY licence family whose name appears in the BODY.
# A body naming >= 2 families is a COMPOSITE grant that a single-string comparator cannot see
# (the Matdata case: one file, MIT for code + CC-BY-4.0 for data + a trademark carve-out).
# Includes ES/PT family names -- the fleet-wide bias retail nomination 2 flagged and nobody fixed.
set -u
slug="$1"
for f in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING; do
  code=$(curl -s -m 20 -o /tmp/f.$$ -w '%{http_code}' "https://raw.githubusercontent.com/$slug/main/$f")
  [ "$code" != "200" ] && continue
  sz=$(wc -c < /tmp/f.$$)
  b=$(tr 'A-Z' 'a-z' < /tmp/f.$$ | tr '\n' ' ')
  fam=""
  case "$b" in *"mit license"*|*"permission is hereby granted, free of charge"*) fam="$fam MIT";; esac
  case "$b" in *"apache license"*) fam="$fam APACHE";; esac
  case "$b" in *"gnu affero general public"*) fam="$fam AGPL";; esac
  case "$b" in *"gnu lesser general public"*) fam="$fam LGPL";; esac
  case "$b" in *"gnu general public"*) fam="$fam GPL";; esac
  case "$b" in *"creative commons"*|*"cc by"*|*"cc-by"*) fam="$fam CC";; esac
  case "$b" in *"business source license"*) fam="$fam BUSL";; esac
  case "$b" in *"mozilla public license"*) fam="$fam MPL";; esac
  case "$b" in *"redistribution and use in source and binary"*) fam="$fam BSD";; esac
  case "$b" in *"this is free and unencumbered software"*) fam="$fam UNLICENSE";; esac
  case "$b" in *"eclipse public license"*) fam="$fam EPL";; esac
  case "$b" in *"open database license"*|*"odbl"*) fam="$fam ODBL";; esac
  case "$b" in *"all rights reserved"*) fam="$fam ARR";; esac
  case "$b" in *"licenseref"*) fam="$fam LICENSEREF";; esac
  # ES / PT -- retail nomination 2, open fleet-wide
  case "$b" in *"todos los derechos reservados"*|*"propietario"*) fam="$fam ES_ARR";; esac
  case "$b" in *"licencia publica general"*|*"licencia pública general"*) fam="$fam ES_GPL";; esac
  case "$b" in *"todos os direitos reservados"*|*"proprietario"*) fam="$fam PT_ARR";; esac
  case "$b" in *"licenca publica geral"*|*"licença pública geral"*) fam="$fam PT_GPL";; esac
  n=$(echo $fam | wc -w)
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$f" "$sz" "$n" "$(echo $fam)"
  break
done
rm -f /tmp/f.$$
