#!/usr/bin/env python3
"""183-P4: prueba de regresion del brazo D sobre las 46 adjudicadas + las 42 nuevas."""
import sys, os, re, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clasifica182 as C
import clasifica183 as D

cdir = sys.argv[1]
oro = {}
for i, l in enumerate(open(sys.argv[2])):
    if i == 0: continue
    f = l.rstrip('\n').split('\t'); oro[f[0]] = f[1]
for i, l in enumerate(open(sys.argv[3])):
    if i == 0: continue
    f = l.rstrip('\n').split('\t'); oro[f[0]] = f[1]

def cuerpo(slug):
    pre = slug.replace('/', '_') + '__'
    for f in os.listdir(cdir):
        if f.startswith(pre):
            return open(os.path.join(cdir, f), encoding='utf-8', errors='replace').read()
    return None

n = okC = okD = 0; cambios = []
for slug, g in sorted(oro.items()):
    t = cuerpo(slug)
    if t is None: continue
    n += 1
    c, _ = C.clasifica(t); d, ev = D.clasifica(t)
    if c == g: okC += 1
    if d == g: okD += 1
    if c != d:
        cambios.append((slug, g, c, d, 'MEJORA' if (d == g and c != g) else ('REGRESION' if (c == g and d != g) else 'NEUTRO')))
print(f"corpus puntuado: {n} filas")
print(f"brazo C: {okC}/{n} = {100*okC/n:.1f}%")
print(f"brazo D: {okD}/{n} = {100*okD/n:.1f}%")
print(f"\ncambios C->D: {len(cambios)}")
for s, g, c, d, k in cambios:
    print(f"  [{k:9}] {s}\n              oro={g}  C={c}  D={d}")
print("\nrecuento por tipo:", {k: sum(1 for x in cambios if x[4] == k) for k in ('MEJORA','REGRESION','NEUTRO')})
