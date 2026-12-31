#!/usr/bin/env bash
# Prueba de renombre por IDENTIDAD DE HEAD, no por parecido de nombre.
# Uso: prueba_renombre.sh VIEJO NUEVO
# VEREDICTO MISMO_REPO sólo si ls-remote HEAD coincide byte a byte en ambos nombres.
viejo="$1"; nuevo="$2"
a=$(git ls-remote "https://github.com/$viejo" HEAD 2>/dev/null | awk '{print $1}')
b=$(git ls-remote "https://github.com/$nuevo" HEAD 2>/dev/null | awk '{print $1}')
if [ -z "$a" ]; then echo -e "$viejo\t$nuevo\tVIEJO_NO_RESUELVE"; exit 0; fi
if [ -z "$b" ]; then echo -e "$viejo\t$nuevo\tNUEVO_NO_RESUELVE"; exit 0; fi
if [ "$a" = "$b" ]; then echo -e "$viejo\t$nuevo\tMISMO_REPO\t$a"; else echo -e "$viejo\t$nuevo\tDISTINTO\t$a\t$b"; fi
