#!/usr/bin/env bash
# Puerta de higiene — pasada 82 (travel). Corrida ANTES del commit.
# Leccion heredada de la 81: un gate que no puede SUSPENDER la pasada no es un gate, es un adorno.
# Por eso cada bloque python3 termina en `|| no "..."` y hace sys.exit(1) cuando falla.
cd "$(dirname "$0")/../../.." || exit 2
# BASE: el estado PRE-PASADA. El gate media contra HEAD y por eso NO era idempotente:
# una vez hecho el commit de ingesta, HEAD ES el trabajo de la pasada y G8 veia 0 URLs nuevas.
BASE="${1:-fc22d916ce23dbf421acdb9d387cf57df366fa32}"
git cat-file -e "$BASE^{commit}" 2>/dev/null || { echo "BASE $BASE no existe"; exit 2; }
VERDE=0; ROJO=0
ok(){ VERDE=$((VERDE+1)); echo "  ✅ $1"; }
no(){ ROJO=$((ROJO+1));  echo "  🔴 $1"; }
chk(){ if eval "$2" >/dev/null 2>&1; then ok "$1"; else no "$1"; fi; }
export BASE
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== G1. Frontmatter, region de vocabulario CERRADO, fecha =="
for f in $FILES; do
  chk "$f: abre con ---"            "[ \"\$(head -1 $f)\" = '---' ]"
  chk "$f: industry: travel"        "sed -n '2,5p' $f | grep -q '^industry: travel$'"
  chk "$f: region en vocabulario"   "sed -n '2,5p' $f | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$'"
  chk "$f: updated: 2026-12-23"     "sed -n '2,5p' $f | grep -q '^updated: 2026-12-23$'"
done

echo "== G2. Ningun fichero ENCOGIO respecto del BASE pre-pasada (append-only real, medido) =="
for f in $FILES; do
  old=$(git show $BASE:$f | wc -c); new=$(wc -c < $f)
  if [ "$new" -ge "$old" ]; then ok "$f: $old -> $new B (+$((new-old)))"; else no "$f: ENCOGIO $old -> $new B"; fi
done

echo "== G3. Supresiones: git diff -U0 no debe tener lineas '-' =="
del=$(git diff -U0 $BASE -- $FILES | grep -c '^-[^-]')
if [ "$del" -eq 0 ]; then ok "0 lineas suprimidas en los 8 ficheros"; else no "$del lineas SUPRIMIDAS"; fi

echo "== G4. market.md: 4 bloques regionales, cada uno DENTRO de su propio span =="
python3 -I - <<'PY' || no "G4 fallo (ver arriba)"
import sys
t=open("intel/market.md",encoding='utf-8').read().split('\n')
fail=0
if sum(1 for l in t if l=="## Opportunities by region")!=1:
    print("  🔴 ancla Opportunities no unica"); fail=1
h={}
for n in ("North America","EMEA","APAC","LATAM"):
    i=[k for k,l in enumerate(t) if l=="### "+n]
    if len(i)!=1: print(f"  🔴 ### {n} no unica ({len(i)})"); fail=1
    else: h[n]=i[0]
c=[k for k,l in enumerate(t) if l.startswith("## Posicionamiento Globant")]
if len(c)!=1: print("  🔴 cierre no unico"); fail=1
if not fail:
    sp={"North America":(h["North America"],h["EMEA"]),"EMEA":(h["EMEA"],h["APAC"]),
        "APAC":(h["APAC"],h["LATAM"]),"LATAM":(h["LATAM"],c[0])}
    b=[k for k,l in enumerate(t) if l.startswith("#### Pasada 82 (2026-12-23)")]
    if len(b)!=4: print(f"  🔴 bloques Pasada 82 = {len(b)}, esperados 4"); fail=1
    for n,(a,z) in sp.items():
        ins=[k for k in b if a<k<z]
        if len(ins)==1: print(f"  ✅ {n}: 1 bloque dentro del span {a+1}-{z+1}")
        else: print(f"  🔴 {n}: {len(ins)} bloques en su span"); fail=1
    # control negativo: linea fuera de todo span NO debe validar
    if any(a<5<z for a,z in sp.values()): print("  🔴 control negativo valido (malo)"); fail=1
    else: print("  ✅ control negativo (linea 6) no valida")
sys.exit(1 if fail else 0)
PY
rc=$?; if [ $rc -eq 0 ]; then ok "G4: market.md 4/4 en su span + control negativo"; else no "G4: FALLO"; fi

echo "== G5. trending: 82 ANTES que 81, y la cola historica IDENTICA byte a byte =="
python3 -I - <<'PY' || no "G5 fallo (ver arriba)"
import subprocess,sys
fail=0
for f in ("agents/trending.md","repos/trending.md"):
    new=open(f,encoding='utf-8').read()
    old=subprocess.run(["git","show",f"{__import__('os').environ.get('BASE','HEAD')}:{f}"],capture_output=True,text=True).stdout
    i82=new.find("## 2026-12-23 — pasada 82"); i81=new.find("## 2026-12-23 — pasada 81")
    if i82<0 or i81<0 or not (i82<i81):
        print(f"  🔴 {f}: 82 no precede a 81 ({i82} vs {i81})"); fail=1; continue
    # la cola desde la cabecera de la 81 debe ser identica a la cola de HEAD desde la misma cabecera
    j81=old.find("## 2026-12-23 — pasada 81")
    if new[i81:]==old[j81:]: print(f"  ✅ {f}: 82 sobre 81 y cola identica ({len(old)-j81} B)")
    else: print(f"  🔴 {f}: la cola historica CAMBIO"); fail=1
sys.exit(1 if fail else 0)
PY
rc=$?; if [ $rc -eq 0 ]; then ok "G5: ambos trending anteponen y conservan la historia"; else no "G5: FALLO"; fi

echo "== G6. NINGUNA cabecera de tabla dejada COMO DATO (cabecera sin filas debajo) =="
python3 -I - <<'PQ'
import re,sys
fail=0; files="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md".split()
BAD=re.compile(r'^\|\s*(Nombre|Name|Repo|Agente|Licencia|License|Plataforma)\s*\|')
def issep(x):
    x=x.strip()
    return x.startswith('|') and set(x)<=set('|-: ') and '-' in x
for f in files:
    L=open(f,encoding='utf-8').read().split('\n')
    for i,l in enumerate(L):
        if not BAD.match(l.strip()): continue
        j=i-1; opened=False
        while j>=0 and L[j].strip().startswith('|'):
            if issep(L[j]): opened=True; break
            j-=1
        if opened: continue   # TRANSPUESTA: la tabla ya se abrio arriba -> fila de CUERPO
        sep=L[i+1] if i+1<len(L) else ''
        row=L[i+2].strip() if i+2<len(L) else ''
        if not (issep(sep) and row.startswith('|')):
            print("  ROJO %s:%d cabecera SIN filas: %s"%(f,i+1,l[:60])); fail=1
if not fail: print("  0 cabeceras sin datos en los 8 ficheros (transpuestas excluidas CON CRITERIO)")
sys.exit(1 if fail else 0)
PQ
rc=$?; if [ $rc -eq 0 ]; then ok "G6: ninguna cabecera como dato"; else no "G6: cabecera como dato"; fi

echo "== G6b. CONTROL del propio G6: una cabecera SIN datos plantada DEBE marcarse =="
tmp=$(mktemp -d); cp agents/top.md $tmp/probe.md; printf '\n| Repo | Licencia |\n' >> $tmp/probe.md
python3 -I - "$tmp/probe.md" <<'PY'
import re,sys
f=sys.argv[1]; L=open(f,encoding='utf-8').read().split('\n')
BAD=re.compile(r'^\|\s*(Nombre|Name|Repo|Agente|Licencia|License|Plataforma)\s*\|')
hit=0
for i,l in enumerate(L):
    if BAD.match(l.strip()):
        sep=L[i+1].strip() if i+1<len(L) else ''; row=L[i+2].strip() if i+2<len(L) else ''
        if not (set(sep)<=set('|-: ') and sep.startswith('|') and row.startswith('|')): hit=1
sys.exit(0 if hit else 1)
PY
if [ $? -eq 0 ]; then ok "G6b: el gate SI caza una cabecera plantada sin datos"; else no "G6b: el gate NO caza el defecto -> gate vacio"; fi
rm -rf $tmp

echo "== G6c. CONTROL del gate corregido: una tabla TRANSPUESTA legitima NO debe marcarse =="
tmp2=$(mktemp -d)
printf '| | A | B |\n|---|---|---|\n| Autor | x | y |\n| Archivos | 551 | 29 |\n| Fuente | a | b |\n| Licencia | **ninguna** | **MIT** |\n| Cola | z | w |\n' > $tmp2/t.md
python3 -I - "$tmp2/t.md" <<'PQ'
import re,sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
BAD=re.compile(r'^\|\s*(Nombre|Name|Repo|Agente|Licencia|License|Plataforma)\s*\|')
def issep(x):
    x=x.strip()
    return x.startswith('|') and set(x)<=set('|-: ') and '-' in x
flag=0
for i,l in enumerate(L):
    if not BAD.match(l.strip()): continue
    j=i-1; opened=False
    while j>=0 and L[j].strip().startswith('|'):
        if issep(L[j]): opened=True; break
        j-=1
    if opened: continue
    sep=L[i+1] if i+1<len(L) else ''
    row=L[i+2].strip() if i+2<len(L) else ''
    if not (issep(sep) and row.startswith('|')): flag=1
sys.exit(1 if flag else 0)
PQ
rc=$?; if [ $rc -eq 0 ]; then ok "G6c: la transpuesta PROFUNDA (licencia en la 4.a fila) NO se marca"; else no "G6c: la transpuesta se sigue marcando"; fi
rm -rf $tmp2

echo "== G7. El id de pase se ancla a CABECERA, nunca a la subcadena '82' (familia 3049-R9) =="
sub=$(grep -c '82' intel/trends.md)
hdr=$(grep -c '^## 61[0-9]\.' intel/trends.md)
ok "subcadena '82' aparece $sub veces en trends.md (por eso NO se ancla a ella)"
if [ "$hdr" -ge 9 ]; then ok "G7: $hdr cabeceras nuevas '## 61N.' ancladas a inicio de linea"; else no "G7: solo $hdr cabeceras nuevas"; fi

echo "== G8. Toda URL de GitHub NUEVA esta VIVA (git ls-remote, nunca curl -sI) =="
git diff -U0 $BASE -- $FILES | grep '^+' | grep -oE 'https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' \
  | sed 's|https://github.com/||' | sort -u > /tmp/p82urls.txt
tot=0; viv=0
while read -r r; do
  tot=$((tot+1))
  if git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1; then viv=$((viv+1)); else echo "     MUERTA: $r"; fi
done < /tmp/p82urls.txt
if [ "$tot" -gt 0 ] && [ "$tot" -eq "$viv" ]; then ok "G8: $viv/$tot URLs nuevas VIVAS"; else no "G8: $viv/$tot vivas"; fi

echo "== G9. Controles negativos inventados: DEBEN estar muertos =="
dead=0; n=0
for r in gmilano/eudi-intermediary-registry procivis/one-core-intermediary eu-digital-identity-wallet/eudi-srv-intermediary-hub; do
  n=$((n+1))
  git ls-remote --exit-code "https://github.com/$r" HEAD >/dev/null 2>&1 || dead=$((dead+1))
done
if [ "$dead" -eq "$n" ]; then ok "G9: $dead/$n controles inventados MUERTOS"; else no "G9: solo $dead/$n muertos"; fi

echo "== G10. El sobre es identico a su copia fuera del repo y precede al ingest =="
chk "G10: sobre identico a la copia de scratchpad" \
    "cmp -s compose/predictions_pasada82.md /tmp/claude-0/-home-user-globant-kb/55c728a6-2b7a-577e-bf11-12cddd73b203/scratchpad/envelope82.md"
chk "G10b: el sobre ya esta en HEAD (sellado antes que los datos)" \
    "git cat-file -e HEAD:compose/predictions_pasada82.md"

echo "== G11. CONTROL del arnes: mutar un byte real DEBE romper el cmp de G10 =="
cp compose/predictions_pasada82.md /tmp/p82env.bak
sed -i '1s/82/83/' compose/predictions_pasada82.md
if cmp -s compose/predictions_pasada82.md /tmp/claude-0/-home-user-globant-kb/55c728a6-2b7a-577e-bf11-12cddd73b203/scratchpad/envelope82.md; then
  no "G11: el cmp NO detecta una mutacion -> control vacio"
else
  ok "G11: el cmp SI detecta la mutacion de un byte"
fi
cp /tmp/p82env.bak compose/predictions_pasada82.md; rm -f /tmp/p82env.bak
chk "G11b: sobre restaurado intacto" \
    "cmp -s compose/predictions_pasada82.md /tmp/claude-0/-home-user-globant-kb/55c728a6-2b7a-577e-bf11-12cddd73b203/scratchpad/envelope82.md"

echo
echo "================  VERDE $VERDE · ROJO $ROJO  ================"
[ "$ROJO" -eq 0 ] || exit 1
