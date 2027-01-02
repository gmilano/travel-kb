#!/usr/bin/env bash
# 199-P3 (nominacion 3 de la 198): APLICAR `| head -1` y comprobar que los 22 pares NO cambian.
# 197-D4: `git ls-remote URL HEAD` casa CUALQUIER ref que TERMINE en HEAD; sin `head -1` un repo
# con refs/remotes/.../HEAD devuelve VARIAS lineas y el comparador compara cadenas concatenadas.
# 191-D3 pgrep | 191-D4 </dev/null | 192-D6 comparacion LINEA A LINEA contra head198.tsv
set -u; cd "$(git rev-parse --show-toplevel)"
[ "$(pgrep -cf 'head199.sh')" -gt 2 ] && { echo "YA CORRIENDO (191-D3)"; exit 1; }
crudo(){ GIT_TERMINAL_PROMPT=0 timeout 30 git ls-remote "https://github.com/$1" HEAD </dev/null 2>/dev/null; }
con_recorte(){ awk '{print substr($1,1,12)}' <<<"$1" | head -1; }   # EL ARREGLO, ahora aplicado
echo "== CONTROLES A MANO, MISMA CORRIDA (189-D1) =="
cp_raw="$(crudo valhalla/valhalla)"; cn_raw="$(crudo gmilano/este-repo-no-existe-199)"
echo "  CTL+ valhalla/valhalla          -> lineas=$(printf '%s' "$cp_raw" | grep -c .)  head1=$(con_recorte "$cp_raw")"
echo "  CTL- gmilano/este-repo-no-...   -> lineas=$(printf '%s' "$cn_raw" | grep -c .)  head1='$(con_recorte "$cn_raw")'"
[ -n "$(con_recorte "$cp_raw")" ] || { echo "CTL+ REVENTADO"; exit 1; }
[ -z "$(con_recorte "$cn_raw")" ] || { echo "CTL- REVENTADO"; exit 1; }
echo "  los dos controles PASAN"; echo
echo -e "par\tviejo\tnuevo\tlineas_v\tlineas_n\tveredicto_CON_recorte" > compose/code/p199-renombrados/head199.tsv
n=0; multi=0
tail -n +2 compose/code/p198-renombrados/head198.tsv | while IFS=$'\t' read -r par viejo nuevo lv ln vsin vcon cambia; do
  rv="$(crudo "$viejo")"; rn="$(crudo "$nuevo")"
  nv=$(printf '%s' "$rv" | grep -c .); nn=$(printf '%s' "$rn" | grep -c .)
  hv="$(con_recorte "$rv")"; hn="$(con_recorte "$rn")"
  if   [ -z "$hv" ] && [ -z "$hn" ]; then v=AMBOS_MUERTOS
  elif [ -z "$hv" ];                 then v=VIEJO_MUERTO
  elif [ -z "$hn" ];                 then v=NUEVO_MUERTO
  elif [ "$hv" = "$hn" ];            then v=RENOMBRADO
  else                                    v=DISTINTOS; fi
  echo -e "$par\t$viejo\t$nuevo\t$nv\t$nn\t$v" >> compose/code/p199-renombrados/head199.tsv
done
echo "== LOS 22 PARES, CON EL ARREGLO APLICADO =="
awk -F'\t' 'NR>1{printf "  %2s  %-38s %-42s v=%-3s n=%-3s %s\n",$1,$2,$3,$4,$5,$6}' compose/code/p199-renombrados/head199.tsv
echo
echo "== COMPARACION LINEA A LINEA CONTRA head198.tsv (192-D6) =="
dif=0
while IFS= read -r l; do
  p=$(cut -f1 <<<"$l"); v198=$(awk -F'\t' -v p="$p" 'NR>1 && $1==p{print $7}' compose/code/p198-renombrados/head198.tsv)
  v199=$(cut -f6 <<<"$l")
  [ "$v198" = "$v199" ] || { echo "  DIFIERE par $p: 198=$v198  199=$v199"; dif=$((dif+1)); }
done < <(tail -n +2 compose/code/p199-renombrados/head199.tsv)
idem=$(( $(tail -n +2 compose/code/p199-renombrados/head199.tsv | wc -l) - dif ))
echo "  pares idenicos: $idem de 22   difieren: $dif"
echo "  sondas: $(( 22*2 + 2 ))  (presupuesto sellado <= 50)"
echo "FIN"
