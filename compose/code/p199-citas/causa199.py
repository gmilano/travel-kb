#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""199-P2: ¿QUE SON las 112 citas NO_SOPORTADA del grupo APENDA?
EL CLASIFICADOR ES EL DE LA LINEA BASE, LITERAL (`192-D6`, `193-D5`): se replica `medir()` de
`soporte198.py:45-62` sin tocar una rama, y SOLO DESPUES se clasifica su `detalle`.
199-D2 (cazado en la v1 de este instrumento): el grupo lo fija el fichero DESTINO, no el CITANTE.
Vocabulario de causas, derivado del CONTROL DE FLUJO de `repara198.py`:
  C4_LINEA_FUERA    NN fuera de rango del fichero citado (rama `not (1<=nn<=len)`)
  C2_FUERA_VENTANA  el token SI esta en el fichero citado pero fuera de [NN-5, NN+5]
  C3_AUSENTE        el token NO esta en ninguna linea del fichero citado
Las tres pueden salir FALSAS para un miembro dado (`Patron 527`).  CERO RED."""
import os,re,subprocess,collections,json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT=['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
      'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
PREP={'agents/trending.md','repos/trending.md'}; VENT=5
cita=re.compile(r'((?:agents|repos|verticals|intel|compose)/[A-Za-z0-9_./-]+\.md):(\d+)')
tok_bt=re.compile(r'`([^`]{3,60})`'); tok_gu=re.compile(r'\u00ab([^\u00bb]{3,80})\u00bb')
def norm(s):
    s=re.sub(r'[*`_~\[\]\u00ab\u00bb]','',s); return re.sub(r'\s+',' ',s).lower()
def tokens(ln,ancho=False):
    out=[]; bruto=tok_bt.findall(ln)+tok_gu.findall(ln)
    if ancho: bruto+=re.findall(r'\*\*([^*]{3,60})\*\*',ln)
    for t in bruto:
        t=t.strip()
        if cita.search(t): continue
        if re.fullmatch(r'\d{2,3}-[PDGFR]\d+',t): continue
        if re.fullmatch(r'Patr\u00f3n \d+|Receta [\w-]+',t): continue
        if len(t)>=3: out.append(t)
    return out
lineas={f:open(f,encoding='utf-8',errors='replace').read().splitlines() for f in CONT}
# ---------- medir(): REPLICA LITERAL de soporte198.py:45-62 ----------
def medir():
    res=collections.Counter(); detalle=[]
    for o in CONT:
        for i,ln in enumerate(lineas[o],1):
            for dest,n in cita.findall(ln):
                if dest not in CONT: continue
                g='PREPENDE' if dest in PREP else 'APENDA'
                tk=tokens(ln)
                if not tk: res[(g,'NO_EVALUABLE')]+=1; continue
                nn=int(n); ls=lineas[dest]
                if not (1<=nn<=len(ls)):
                    res[(g,'NO_SOPORTADA')]+=1; detalle.append((g,o,i,dest,nn,'FUERA DE RANGO',tk)); continue
                diana=norm(ls[nn-1])
                if any(norm(t) in diana for t in tk): res[(g,'SOPORTADA')]+=1
                else: res[(g,'NO_SOPORTADA')]+=1; detalle.append((g,o,i,dest,nn,ls[nn-1][:55],tk))
    return res,detalle
r,det=medir()
print("== comparacion LINEA A LINEA con la linea base sellada (192-D6) ==")
for g in ('PREPENDE','APENDA'):
    print(f"  {g:9s} SOPORTADA={r[(g,'SOPORTADA')]:4d}  NO_SOPORTADA={r[(g,'NO_SOPORTADA')]:4d}  NO_EVALUABLE={r[(g,'NO_EVALUABLE')]:4d}")
base=r[('APENDA','NO_SOPORTADA')]
print(f"  APENDA NO_SOPORTADA medido={base}  sellado=112  -> {'COINCIDE' if base==112 else 'NO COINCIDE'}")
assert base==112, "el clasificador NO reproduce la linea base: no se puntua"
print()
ap=[d for d in det if d[0]=='APENDA']
N={f:[norm(x) for x in v] for f,v in lineas.items()}
causa=collections.Counter(); sub=collections.defaultdict(list)
for g,o,i,dest,nn,diana,tk in ap:
    ls=lineas[dest]
    if not (1<=nn<=len(ls)): c='C4_LINEA_FUERA'
    else:
        lo,hi=max(1,nn-VENT),min(len(ls),nn+VENT)
        if any(norm(t) in N[dest][k-1] for t in tk for k in range(lo,hi+1)): c='C0_REPARABLE_EN_VENTANA'
        elif any(norm(t) in x for t in tk for x in N[dest]):                 c='C2_FUERA_VENTANA'
        else:                                                               c='C3_AUSENTE'
    causa[c]+=1; sub[c].append((f'{o}:{i}',f'{dest}:{nn}',tk[:2]))
print(f"== causas sobre las {len(ap)} NO_SOPORTADA de APENDA ==")
for c,n in causa.most_common(): print(f"  {c:24s} {n:4d}  {100*n/len(ap):5.1f}%")
tres=sum(n for _,n in causa.most_common(3))
print(f"\n  suma de las 3 mayores : {tres} de {len(ap)}  ({100*tres/len(ap):.1f}%)")
print(f"  ¿cajon residual OTROS?: NO (ninguna causa es 'otros'; las 3/4 son ramas del codigo)")
print("\n== muestra adjudicable a mano, 4 por causa (190-P1) ==")
for c,_ in causa.most_common():
    print(f"-- {c} --")
    for a,b,t in sub[c][:4]: print(f"   {a:28s} -> {b:28s} token={t}")
json.dump({k:[[a,b,t] for a,b,t in v] for k,v in sub.items()},
          open('compose/code/p199-citas/causa199.json','w'),indent=1,ensure_ascii=False)
print("\nFIN")
