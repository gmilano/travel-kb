#!/usr/bin/env bash
# pasada 190 -- 190-P3. COPYING* como grafia de primer nivel (nominacion 4 de la 190).
# 89-D9, septima vez pagado: un barrido de 4 grafias no prueba ausencia de concesion.
# 4 grafias COPYING* x 3 ramas = 12 sondas por slug.
# 188-D4: el canal se prueba con un slug inexistente ANTES de contar.
# 189-D1: control POSITIVO (airsim/stdair, que sirve COPYING) en la MISMA corrida.
# curl -sI es inservible en este entorno (21.a pasada): se usa -o /dev/null -w '%{http_code}'.
set -u
s="$1"
for g in COPYING COPYING.LESSER COPYING.txt COPYING.md; do
  for r in HEAD main master; do
    u="https://raw.githubusercontent.com/$s/$r/$g"
    c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "$u" 2>/dev/null)
    if [ "$c" = "200" ]; then
      b=$(curl -s --max-time 15 "$u" 2>/dev/null | head -c 400 | tr '\n\t' '  ' | sed 's/  */ /g')
      printf '%s\t%s\t%s\t200\t%s\n' "$s" "$g" "$r" "$b"
      exit 0
    fi
  done
done
printf '%s\t-\t-\t404\t-\n' "$s"
