#!/bin/bash
# Auditoría de la pasada 81 (travel) — ESCRITA Y CORRIDA ANTES DEL COMMIT.
# Cada control imprime VERDE/ROJO. Los controles NEGATIVOS deben fallar donde
# deben fallar: un control que ya no puede fallar es peor que no tener control.
cd "$(dirname "$0")/../../.." || exit 2
V=0; R=0
ok(){ echo "  ✅ $1"; V=$((V+1)); }
no(){ echo "  🔴 $1"; R=$((R+1)); }
F="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== C1 frontmatter presente y bien formado (8) =="
for f in $F; do [ "$(head -1 "$f")" = "---" ] && ok "$f" || no "$f sin frontmatter"; done

echo "== C2 region en VOCABULARIO CERRADO (8) =="
for f in $F; do
  r=$(sed -n '1,6p' "$f" | grep -m1 '^region:' | sed 's/^region: *//')
  case "$r" in "North America"|EMEA|APAC|LATAM|Global) ok "$f region=$r";; *) no "$f region ILEGAL: '$r'";; esac
done

echo "== C3 updated == 2026-12-23 (8) =="
for f in $F; do
  [ "$(sed -n '1,6p' "$f" | grep -m1 '^updated:')" = "updated: 2026-12-23" ] && ok "$f" || no "$f updated incorrecto"
done

echo "== C4 NINGÚN fichero encogió frente a HEAD (8) =="
for f in $F; do
  a=$(git show HEAD:"$f" | wc -l); b=$(wc -l < "$f")
  [ "$b" -ge "$a" ] && ok "$f $a->$b" || no "$f ENCOGIÓ $a->$b"
done

echo "== C5 los 4 bloques regionales, cada uno DENTRO de su propio span =="
python3 -I - <<'PY' || no "C5 falló"
import re, sys
ls=open("intel/market.md").read().splitlines()
m={}
for i,l in enumerate(ls):
    if re.fullmatch(r"### (North America|EMEA|APAC|LATAM)",l): m[l[4:]]=i
    if re.fullmatch(r"## Posicionamiento Globant",l): m.setdefault("_fin",i)
o=["North America","EMEA","APAC","LATAM","_fin"]
sp={o[k]:(m[o[k]],m[o[k+1]]) for k in range(4)}
p=[i for i,l in enumerate(ls) if l.startswith("#### Pasada 81")]
bien=sum(1 for i in p if len([r for r,(a,b) in sp.items() if a<i<b])==1)
print(f"  {'✅' if (len(p)==4 and bien==4) else '🔴'} bloques=%d dentro-de-su-span=%d"%(len(p),bien))
# C5b NEGATIVO: una línea fuera de todo span NO debe validar
fuera=len(ls)-1
mal=[r for r,(a,b) in sp.items() if a<fuera<b]
print(f"  {'✅' if not mal else '🔴'} control negativo (última línea fuera de todo span): {mal or 'fuera ✅'}")
sys.exit(0 if (len(p)==4 and bien==4 and not mal) else 1)
PY

echo "== C6 trending APPEND-ONLY: 81 por encima de 80, historia conservada =="
for f in agents/trending.md repos/trending.md; do
  a=$(grep -n '^## 2026-12-23 — pasada 81' "$f" | head -1 | cut -d: -f1)
  b=$(grep -n '^## 2026-12-19 — pasada 80' "$f" | head -1 | cut -d: -f1)
  if [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ]; then ok "$f 81@$a < 80@$b"; else no "$f orden incorrecto (81@$a 80@$b)"; fi
  # 🔴 GATE CORREGIDO: la primera versión supuso que el preámbulo medía 11 líneas
  # en los DOS ficheros. Medido: la historia empieza en la 17 (agents) y en la 16
  # (repos). El offset se MIDE, no se supone — que es la misma obligación que la
  # KB aplica a los punteros de región.
  off=$(git show HEAD:"$f" | grep -n '^## ' | head -1 | cut -d: -f1)
  git show HEAD:"$f" | tail -n +"$off" > /tmp/h_old.$$
  tail -n "$(wc -l < /tmp/h_old.$$)" "$f" > /tmp/h_new.$$
  if cmp -s /tmp/h_old.$$ /tmp/h_new.$$; then ok "$f cola histórica IDÉNTICA desde la línea $off"
  else no "$f la cola histórica CAMBIÓ (offset $off)"; fi
  # C6b NEGATIVO: si se altera la cola, el control DEBE fallar.
  { cat /tmp/h_old.$$; echo "LINEA PLANTADA"; } > /tmp/h_mut.$$
  cmp -s /tmp/h_old.$$ /tmp/h_mut.$$ && no "$f C6b: el control no discrimina" \
    || ok "$f C6b: una cola alterada SÍ se detecta"
  rm -f /tmp/h_old.$$ /tmp/h_new.$$ /tmp/h_mut.$$
done

echo "== C7 ninguna fila-PLANTILLA colada como dato (sólo líneas AÑADIDAS, fuera de code spans) =="
# 🔴 GATE CORREGIDO Y LA FILA FUE INSPECCIONADA ANTES DE TOCARLO. La primera
# versión disparó en intel/trends.md:13294, que (a) YA ESTABA EN HEAD —no es de
# esta pasada— y (b) es PROSA que CITA una fila de cabecera DENTRO DE COMILLAS
# INVERSAS como ejemplo del defecto que una pasada anterior describía. Citar el
# defecto no es cometerlo. El gate corregido mira sólo lo AÑADIDO y descarta los
# tramos entre comillas inversas.
python3 -I - <<'PY' || no "C7 falló"
import re, subprocess, sys
d = subprocess.run(["git","diff","-U0","--","agents","repos","verticals","intel","compose"],
                   capture_output=True, text=True).stdout
anadidas = [l[1:] for l in d.splitlines()
            if l.startswith("+") and not l.startswith("+++")]
# 🔴 SEGUNDA CORRECCIÓN DE C7, Y LAS FILAS SE INSPECCIONARON ANTES: la versión
# anterior marcaba `| Repo | Licencia | ★ | Empujado | Qué es |` como defecto.
# **No lo es: es la CABECERA de una tabla con filas reales debajo.** El defecto
# que el encargo prohíbe es una cabecera o una fila de ejemplo QUE QUEDA COMO
# DATO, es decir una tabla SIN filas de datos. Eso es lo que se mide ahora,
# sobre el fichero entero y no sobre el diff, porque una tabla vacía puede
# quedar vacía sin que su cabecera sea una línea añadida.
PALABRA = re.compile(r"^\|\s*(nombre|repo|licencia|name|license)\s*\|", re.I)
SEP = re.compile(r"^\|[\s:|-]+\|?\s*$")
def tablas_vacias(ruta):
    ls = open(ruta).read().splitlines()
    malas = []
    for i, l in enumerate(ls):
        if not PALABRA.match(l.strip()):
            continue
        if i + 1 >= len(ls) or not SEP.match(ls[i+1].strip()):
            continue                      # no es una tabla: cabecera sin separador
        j = i + 2
        datos = 0
        while j < len(ls) and ls[j].strip().startswith("|"):
            datos += 1; j += 1
        if datos == 0:
            malas.append(f"{ruta}:{i+1}")
    return malas
FICH = ["agents/top.md","agents/trending.md","repos/foundations.md",
        "repos/trending.md","verticals/solutions.md","intel/market.md",
        "intel/trends.md","compose/patterns.md"]
malas = [m for f in FICH for m in tablas_vacias(f)]
print(f"  {'✅' if not malas else '🔴'} tablas con CABECERA y CERO filas de datos: {len(malas)}"
      + ("" if not malas else f" -> {malas[:3]}"))
# C7b NEGATIVO: una tabla plantada sin datos DEBE dispararlo.
import tempfile, os
fd, tmp = tempfile.mkstemp(suffix=".md"); os.close(fd)
open(tmp,"w").write("| Nombre | Repo | Licencia |\n|---|---|---|\n\ntexto\n")
detecta = bool(tablas_vacias(tmp))
open(tmp,"w").write("| Nombre | Repo | Licencia |\n|---|---|---|\n| a | b | c |\n")
no_detecta = not tablas_vacias(tmp)
os.unlink(tmp)
print(f"  {'✅' if detecta else '🔴'} C7b: tabla plantada SIN datos detectada")
print(f"  {'✅' if no_detecta else '🔴'} C7c: tabla CON datos NO se marca")
sys.exit(0 if (not malas and detecta and no_detecta) else 1)
PY

echo "== C8 toda URL de github añadida esta pasada, VIVA por git ls-remote =="
git diff -U0 -- $F | grep '^+' | grep -oE 'https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' \
  | sed 's#https://github.com/##' | sort -u > /tmp/urls.$$
n=$(wc -l < /tmp/urls.$$); viv=0
while read -r r; do git ls-remote --exit-code -h "https://github.com/$r" >/dev/null 2>&1 && viv=$((viv+1)) || echo "     MUERTO: $r"; done < /tmp/urls.$$
[ "$viv" -eq "$n" ] && ok "$viv/$n URLs vivas" || no "sólo $viv de $n vivas"
rm -f /tmp/urls.$$

echo "== C9 NEGATIVO de C8: grafías plausibles e inventadas deben estar MUERTAS =="
mu=0
for r in sirosfoundation/siros-wrpac-tools eu-digital-identity-wallet/eudi-srv-web-relyingparty-registration NEGATIVO/parte-usuaria-pangolina; do
  git ls-remote --exit-code -h "https://github.com/$r" >/dev/null 2>&1 || mu=$((mu+1))
done
[ "$mu" -eq 3 ] && ok "3/3 controles negativos MUERTOS" || no "sólo $mu de 3 muertos"

echo "== C10 el instrumento importa sin efectos y pasa sus propios controles =="
python3 -I compose/pasada81_invariante_licencia.py >/tmp/inv.$$ 2>&1
grep -q "13/13 OK (5 negativos)" /tmp/inv.$$ && ok "invariante de licencia 13/13" || { no "controles del invariante"; cat /tmp/inv.$$; }
python3 -I compose/pasada81_sonda_virginidad.py >/tmp/son.$$ 2>&1
grep -q "18/18 OK (8 negativos)" /tmp/son.$$ && ok "sonda de virginidad 18/18" || no "controles de la sonda"
rm -f /tmp/inv.$$ /tmp/son.$$

echo "== C11 el sobre de predicciones NO cambió desde su sellado =="
cmp -s compose/predictions_pasada81.md /tmp/claude-0/-home-user-globant-kb/f3e8ea5f-f1ad-5eb9-95f2-fe7ece9558a5/scratchpad/sobre81_offrepo.md \
  && ok "sobre idéntico a la copia fuera del repo" || no "EL SOBRE CAMBIÓ"
h=$(sha256sum compose/predictions_pasada81.md | cut -c1-12)
[ "$h" = "eaced1871400" ] && ok "digest del sobre = eaced1871400" || no "digest del sobre = $h (esperado eaced1871400)"

echo "== C12 NEGATIVO de C11: una mutación de un byte DEBE romper el digest =="
# 🔴 GATE CORREGIDO: la primera versión mutaba la cadena «eaced», que es el
# DIGESTO y NO está dentro del fichero. sed no cambiaba nada y el control se
# acusaba a sí mismo de no discriminar. Ahora se muta una cadena que sí existe.
grep -q 'Sobre de predicciones' compose/predictions_pasada81.md \
  || no "C12: la cadena a mutar no existe, el control sería vacío"
sed 's/Sobre de predicciones/SOBRE de predicciones/' compose/predictions_pasada81.md > /tmp/mut.$$
cmp -s /tmp/mut.$$ compose/predictions_pasada81.md && no "C12: la mutación no mutó nada"
[ "$(sha256sum /tmp/mut.$$ | cut -c1-12)" != "eaced1871400" ] && ok "la mutación rompe el digest" || no "el digest no discrimina"
rm -f /tmp/mut.$$

echo "== C13 serie de ruido local: exactamente UN '#21' nuevo =="
c=$(grep -c 'Serie de ruido #21' intel/trends.md)
[ "$c" -eq 1 ] && ok "Serie de ruido #21 aparece 1 vez" || no "aparece $c veces"

echo "== C14 sin basura de python en el árbol =="
if git status --porcelain | grep -qE '__pycache__|\.pyc$'; then no "hay __pycache__/.pyc"; else ok "sin __pycache__/.pyc"; fi

echo
echo "RESULTADO: VERDE=$V  ROJO=$R"
[ "$R" -eq 0 ] || exit 1
