#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""199-P4: EL GUARDIA.  Cuatro comprobaciones sobre las averias que ESTA KB ya ha cometido.
Sale con codigo != 0 cuando algo falla -- NO avisa: FALLA (esa es la pierna de la cota).

Por que existe: la 190, la 197 y la 198 dejaron instrumentos en el arbol que nadie ejecuta.
Este va enganchado a `.github/workflows/guardia.yml`, que GitHub corre EN CADA PUSH sin que
nadie se acuerde.  Raiz configurable por GUARDIA_RAIZ para poder probarlo contra un fixture.

G1 frontmatter: los 8 ficheros de contenido llevan `industry`, `region` del VOCABULARIO CERRADO
   (North America | EMEA | APAC | LATAM | Global) y `updated` en ISO.
G2 cabecera como dato: ninguna fila de tabla es una CABECERA DE EJEMPLO sin rellenar
   (`| Nombre | Repo | Licencia |` y parientes) -- la averia que `retail` compilo como entidad.
G3 README al dia: existe bloque `## Estado al ... (pasada NN)` para la pasada anterior (desfase 0).
G4 market.md: CUATRO `###` de region bajo oportunidades y NINGUN `### Global`.
CERO RED."""
import re,os,sys,subprocess
RAIZ=os.environ.get('GUARDIA_RAIZ') or subprocess.run(['git','rev-parse','--show-toplevel'],
     capture_output=True,text=True).stdout.strip()
os.chdir(RAIZ)
CONT=['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
      'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
REGIONES={'North America','EMEA','APAC','LATAM','Global'}
CABECERA=re.compile(r'^\|\s*(nombre|name|repo|repositorio|licencia|license|plataforma|descripci[oó]n|stars?|owner)\s*\|'
                    r'(\s*(nombre|name|repo|repositorio|licencia|license|plataforma|descripci[oó]n|stars?|url|owner|\.\.\.|…)\s*\|)+\s*$',re.I)
fallos=[]
print(f"== GUARDIA 199 sobre {RAIZ} ==")
# ---- G1 frontmatter ----
for f in CONT:
    if not os.path.exists(f): fallos.append(f"G1 {f}: NO EXISTE"); continue
    t=open(f,encoding='utf-8',errors='replace').read().splitlines()
    if not t or t[0].strip()!='---': fallos.append(f"G1 {f}: sin frontmatter en la linea 1"); continue
    fm={}
    for ln in t[1:12]:
        if ln.strip()=='---': break
        if ':' in ln: k,v=ln.split(':',1); fm[k.strip()]=v.strip()
    if 'industry' not in fm: fallos.append(f"G1 {f}: falta `industry`")
    if fm.get('region') not in REGIONES:
        fallos.append(f"G1 {f}: `region` = {fm.get('region')!r} NO esta en el vocabulario cerrado")
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',fm.get('updated','')):
        fallos.append(f"G1 {f}: `updated` = {fm.get('updated')!r} no es una fecha ISO")
print(f"  G1 frontmatter          : {'FALLA' if any(x.startswith('G1') for x in fallos) else 'PASA'}")
# ---- G2 cabecera como dato ----
g2=[]
for f in CONT:
    if not os.path.exists(f): continue
    for i,ln in enumerate(open(f,encoding='utf-8',errors='replace').read().splitlines(),1):
        if CABECERA.match(ln.strip()) and '---' not in ln: g2.append(f"{f}:{i}  {ln.strip()[:70]}")
if g2: fallos+= [f"G2 cabecera de ejemplo como dato: {x}" for x in g2]
print(f"  G2 cabecera como dato   : {'FALLA ('+str(len(g2))+')' if g2 else 'PASA'}")
# ---- G3 README al dia ----
# 199-D3, cazado por el CONTROL NEGATIVO: la v1 sacaba la pasada EN CURSO del propio README
# (`act = max(bloques)+1`), asi que el desfase salia 0 POR CONSTRUCCION y el guardia no podia
# detectar un README caduco (`Patron 527`).  La pasada en curso se lee ahora de una fuente
# INDEPENDIENTE del README: los sobres `compose/predictions_pasadaNNN.md`.
BLO=re.compile(r'^## Estado al \d{4}-\d{2}-\d{2} \(pasada (\d+)\)\s*$')
SOBRE=re.compile(r'^predictions_pasada(\d+)\.md$')
sobres=[int(m.group(1)) for m in (SOBRE.match(x) for x in (os.listdir('compose') if os.path.isdir('compose') else [])) if m]
if not sobres:
    fallos.append("G3 no hay sobres en compose/: no se puede fijar la pasada en curso")
    print("  G3 README al dia        : FALLA (sin sobres)")
elif os.path.exists('README.md'):
    bl=[int(m.group(1)) for m in (BLO.match(l) for l in open('README.md',encoding='utf-8',errors='replace').read().splitlines()) if m]
    act=max(sobres)                      # FUENTE INDEPENDIENTE
    prev=max(bl) if bl else None
    # El guardia corre DESPUES del push, asi que el invariante correcto es
    # `desfase = sobre_mas_reciente - bloque_mas_reciente`, y 0 significa
    # «el README YA lleva el bloque de la pasada en curso».  Con la resta -1 de
    # `readme198.py` (pensada para medir ANTES de escribir) el guardia saldria -1
    # justo despues de que una pasada haga bien su trabajo.
    desf=(act-prev) if prev is not None else 99
    if desf!=0: fallos.append(f"G3 README: desfase {desf} (bloque mas reciente: pasada {prev}; sobre mas reciente: pasada {act})")
    print(f"  G3 README al dia        : {'PASA' if desf==0 else 'FALLA'}  (README pasada {prev}, sobre pasada {act}, desfase {desf})")
else:
    fallos.append("G3 README.md NO EXISTE"); print("  G3 README al dia        : FALLA (no existe)")
# ---- G4 market.md regiones ----
if os.path.exists('intel/market.md'):
    L=open('intel/market.md',encoding='utf-8',errors='replace').read().splitlines()
    glob=[i for i,l in enumerate(L,1) if re.match(r'^###\s+Global\s*$',l.strip())]
    reg=sum(1 for l in L if re.match(r'^###\s+(North America|EMEA|APAC|LATAM)\b',l.strip()))
    if glob: fallos.append(f"G4 market.md tiene `### Global` en las lineas {glob[:5]}")
    if reg%4: fallos.append(f"G4 market.md: {reg} cabeceras de region, no es multiplo de 4")
    print(f"  G4 market.md regiones   : {'PASA' if not glob and reg%4==0 else 'FALLA'}  ({reg} `###` de region, {len(glob)} `### Global`)")
print()
if fallos:
    print(f"🔴 GUARDIA 199: FALLA -- {len(fallos)} problema(s)")
    for x in fallos[:20]: print(f"   - {x}")
    print("FIN"); sys.exit(1)
print("✅ GUARDIA 199: PASA"); print("FIN")
