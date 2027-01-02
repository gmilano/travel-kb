#!/usr/bin/env bash
# `194-P1` (nominacion 1 de la 193). CERO RED.
# Un paso de grep por CADA hallazgo candidato, ANTES de escribirlo en ningun fichero.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p194-grep
: > "$OUT/grep194.txt"
q() { # q <id> <descripcion> <patron...>
  local id="$1"; shift; local desc="$1"; shift
  { echo "### $id -- $desc"
    for pat in "$@"; do
      echo "--- patron: $pat"
      grep -rnE "$pat" --include='*.md' --include='*.py' --include='*.sh' . | grep -v '^./compose/predictions_pasada194' | head -6
    done
    echo
  } >> "$OUT/grep194.txt"
}

q C1 "El canal CLAUSULA (concesion sin titulo) ya implementado" \
   'CLAUSULA' "concesion SIN TITULO|sin titulo, resuelto por clausula"
q C2 "curl -sI devuelve 200 Connection Established sobre un 404" \
   '200 Connection Established' 'Patr[oó]n 305'
q C3 "wcampbell0x2a/asterix-rs clasificado como MIT sin titulo" \
   'asterix-rs'
q C4 "Dos convenciones de nombre de fichero de cuerpo en el mismo corpus" \
   'owner_repo|dos convenciones|convenciones de nombre|__main__|__master__'
q C5 "La tasa de cuerpos que no resuelven por titulo" \
   'no resuelve.*t[ií]tulo|NO_RESUELVE' 'sin t[ií]tulo'
q C6 "Quittio/quittio sin clasificar" \
   'Quittio|quittio'
echo "escrito $OUT/grep194.txt"
