#!/usr/bin/env bash
# 198-P4 (nominacion 4 de la 197): >>cuantos de los 23 pares de renombrado YA PUBLICADOS
# cambian de veredicto al poner `| head -1` al comparador de HEAD?<<
#
# 197-D4: `git ls-remote URL HEAD` casa CUALQUIER ref que TERMINE en HEAD.  `odoo/odoo`
# devuelve 3 lineas (HEAD, refs/remotes/dev/HEAD, refs/remotes/odoo-dev/HEAD) frente a 1 de
# `valhalla/valhalla`.  De 19 sondas que capturan un hash para compararlo, 17 NO recortan, y
# el comparador sin recorte concatena los hashes => "HEAD distinto => homonimo, no sucesor":
# falso negativo en la direccion exacta que importa.
#
# ECONOMIA DE RED, declarada: las dos versiones (con y sin `| head -1`) son dos LECTURAS DE
# LA MISMA SALIDA, asi que se sondea UNA VEZ por slug y se derivan las dos.  No hace falta
# sondear dos veces para comparar dos parseos.  Presupuesto sellado: <= 50 sondas.
# 191-D3 `pgrep`, 191-D4 `</dev/null`, 187-D3 re-sondeo de todo cambio de veredicto.
cd "$(git rev-parse --show-toplevel)" || exit 1
OUT=compose/code/p198-renombrados
if [ "$(pgrep -cf 'head198.sh')" -gt 2 ]; then echo "YA CORRIENDO (191-D3)"; exit 1; fi

# crudo(): UNA sonda, salida integra
crudo(){ timeout 30 git ls-remote "https://github.com/$1" HEAD </dev/null 2>/dev/null; }
# las dos lecturas de esa MISMA salida
sin_recorte(){ awk '{print substr($1,1,12)}' <<<"$1" | tr '\n' ' ' | sed 's/ $//'; }   # como sucesor189.sh
con_recorte(){ awk '{print substr($1,1,12)}' <<<"$1" | head -1; }                      # el arreglo

declare -A RAW NL
sondas=0
sonda(){  # $1 = slug ; cachea para no gastar cuota dos veces por el mismo slug
  if [ -z "${RAW[$1]+x}" ]; then
    RAW[$1]="$(crudo "$1")"; NL[$1]=$(printf '%s' "${RAW[$1]}" | grep -c . )
    sondas=$((sondas+1))
  fi
}

echo "== controles ESCRITOS A MANO, misma corrida (189-D1) =="
sonda pytorch/torchrec; sonda meta-pytorch/torchrec
sonda valhalla/valhalla; sonda graphhopper/graphhopper
sonda odoo/odoo
cp1=$(con_recorte "${RAW[pytorch/torchrec]}"); cp2=$(con_recorte "${RAW[meta-pytorch/torchrec]}")
cn1=$(con_recorte "${RAW[valhalla/valhalla]}"); cn2=$(con_recorte "${RAW[graphhopper/graphhopper]}")
echo "  CTL+ pytorch/torchrec == meta-pytorch/torchrec : $cp1 / $cp2 -> $([ "$cp1" = "$cp2" ] && echo IGUAL || echo DISTINTO) (debe IGUAL)"
echo "  CTL- valhalla == graphhopper                   : $cn1 / $cn2 -> $([ "$cn1" = "$cn2" ] && echo IGUAL || echo DISTINTO) (debe DISTINTO)"
[ -n "$cp1" ] && [ "$cp1" = "$cp2" ] || { echo "CONTROL POSITIVO ROTO"; exit 1; }
[ "$cn1" = "$cn2" ] && { echo "CONTROL NEGATIVO ROTO"; exit 1; }
echo "  CTL-multilinea odoo/odoo: ${NL[odoo/odoo]} lineas; sin recorte = «$(sin_recorte "${RAW[odoo/odoo]}")»"
echo "  CTL-multilinea odoo/odoo:              con recorte = «$(con_recorte "${RAW[odoo/odoo]}")»"
[ "${NL[odoo/odoo]}" -gt 1 ] || echo "  ⚠️ odoo/odoo ya NO devuelve varias lineas: 197-D4 no es reproducible hoy"
echo "  los controles PASAN"
echo

printf '%s\n' "par	viejo	nuevo	lineas_v	lineas_n	veredicto_SIN_recorte	veredicto_CON_recorte	cambia" > "$OUT/head198.tsv"
n=0; cambios=0
while IFS=$'\t' read -r viejo nuevo resto; do
  [ -z "$viejo" ] && continue
  n=$((n+1))
  sonda "$viejo"; sonda "$nuevo"
  sv=$(sin_recorte "${RAW[$viejo]}"); sn=$(sin_recorte "${RAW[$nuevo]}")
  cv=$(con_recorte "${RAW[$viejo]}"); cn=$(con_recorte "${RAW[$nuevo]}")
  if   [ -z "$sv" ] || [ -z "$sn" ]; then v1=NO_RESUELVE
  elif [ "$sv" = "$sn" ]; then v1=RENOMBRADO; else v1=NO_RENOMBRADO; fi
  if   [ -z "$cv" ] || [ -z "$cn" ]; then v2=NO_RESUELVE
  elif [ "$cv" = "$cn" ]; then v2=RENOMBRADO; else v2=NO_RENOMBRADO; fi
  ch=no; [ "$v1" != "$v2" ] && { ch=SI; cambios=$((cambios+1)); }
  printf '%s\n' "$n	$viejo	$nuevo	${NL[$viejo]}	${NL[$nuevo]}	$v1	$v2	$ch" >> "$OUT/head198.tsv"
  printf '  %2d/%s  %-14s -> %-14s  %s\n' "$n" "$TOT" "$v1" "$v2" "$([ "$ch" = SI ] && echo "🔴 CAMBIA  $viejo -> $nuevo" || echo "$viejo")"
done < <(cut -f2,3 compose/code/p192-renombrados/correcciones192.tsv | tail -n +2)

echo
echo "pares evaluados            : $n"
echo "sondas de red consumidas   : $sondas  (presupuesto sellado: <= 50)"
echo "pares que CAMBIAN veredicto: $cambios"
echo
echo "== 187-D3: re-sondeo de cada par que cambia =="
if [ "$cambios" -eq 0 ]; then echo "  (ninguno cambia: nada que re-sondear)"; fi
while IFS=$'\t' read -r i viejo nuevo lv ln v1 v2 ch; do
  [ "$ch" = "SI" ] || continue
  r1="$(crudo "$viejo")"; r2="$(crudo "$nuevo")"; sondas=$((sondas+2))
  echo "  re-sondeo $viejo: $(printf '%s' "$r1" | grep -c .) lineas / $nuevo: $(printf '%s' "$r2" | grep -c .) lineas"
done < <(tail -n +2 "$OUT/head198.tsv")

echo
echo "=== 198-P4: pares que cambian de veredicto = $cambios  (cota: [1,6])"
if [ "$cambios" -ge 1 ] && [ "$cambios" -le 6 ]; then echo "    -> ACIERTO"
elif [ "$cambios" -eq 0 ]; then echo "    -> REFUTADA (pierna BAJA): el defecto es LATENTE, no realizado"
else echo "    -> REFUTADA (pierna ALTA)"; fi
echo "sondas totales: $sondas"
echo "FIN"
