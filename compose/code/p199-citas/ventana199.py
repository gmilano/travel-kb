#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""199-P6: de las 112 NO_SOPORTADA de APENDA, ¿cuantas encuentra una ventana de +-40?
EN SECO: no reescribe nada.  Mismo clasificador que la linea base (192-D6).
Se publica la CURVA completa, no solo el punto de la cota (193-D6: distribucion por miembro).
Y se declara la AMBIGUEDAD: cuantas de las halladas aparecen en >1 linea de la ventana.  CERO RED."""
import os,re,subprocess,collections,json
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'causa199.py')).read().split("r,det=medir()")[0])
r,det=medir()
assert r[('APENDA','NO_SOPORTADA')]==112, "linea base no reproducida"
ap=[d for d in det if d[0]=='APENDA']
N={f:[norm(x) for x in v] for f,v in lineas.items()}
def halla(tk,dest,nn,w):
    ls=N[dest]; lo,hi=max(1,nn-w),min(len(ls),nn+w)
    hits=[k for k in range(lo,hi+1) if any(norm(t) in ls[k-1] for t in tk)]
    return hits
print("== CURVA: citas de las 112 cuyo token aparece dentro de +-w ==")
print(f"  {'w':>4s} {'halladas':>9s} {'%':>7s} {'ambiguas':>9s}")
curva={}
for w in (5,10,20,40,80,160,1000000):
    h=[d for d in ap if halla(d[6],d[3],d[4],w)]
    amb=[d for d in h if len(halla(d[6],d[3],d[4],w))>1]
    curva[w]=(len(h),len(amb))
    et='todo el fichero' if w==1000000 else f'+-{w}'
    print(f"  {et:>15s} {len(h):9d} {100*len(h)/112:6.1f}% {len(amb):9d}")
print(f"\nCOTA 199-P6: ventana +-40 halla {curva[40][0]} de 112  (piernas selladas: 10 a 45)")
print(f"  de ellas AMBIGUAS (>1 linea candidata en la ventana): {curva[40][1]}")
print(f"  y el techo absoluto (todo el fichero, sin ventana)  : {curva[1000000][0]} de 112")
print("\n== los 12 primeros hallados a +-40, para adjudicar a mano (190-P1) ==")
n=0
for g,o,i,dest,nn,diana,tk in ap:
    hits=halla(tk,dest,nn,40)
    if not hits: continue
    n+=1
    if n>12: break
    k=min(hits,key=lambda h:abs(h-nn))
    print(f"  {o}:{i}  ->  {dest}:{nn}  desfase={k-nn:+d}  cand={len(hits)}  token={tk[:1]}")
    print(f"      linea {k}: {lineas[dest][k-1].strip()[:110]}")
json.dump({str(k):v for k,v in curva.items()},open('compose/code/p199-citas/ventana199.json','w'),indent=1)
print("\nFIN")
