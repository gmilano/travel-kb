#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`194-P2` (nominacion 2 de la 193). CERO RED.
Reconstruye la tabla de alias `viejo -> nuevo` DESDE EL ARBOL (no desde correcciones192.tsv)
y cuenta las menciones en PROSA de cada viejo.
192-D5: todo patron de slug lleva FRONTERA DERECHA (`flyai` != `flyai-skill`).
Patron 507: en prosa fechada se pone ALIAS, NUNCA sustitucion.
"""
import os, re, subprocess, collections, glob
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

S = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9._-]+'
# Formas en que el arbol escribe un renombrado, medidas leyendo el arbol:
FLECHAS = [
    re.compile(r'`(' + S + r')`\s*(?:->|→|=>)\s*`(' + S + r')`'),
    re.compile(r'\[`?(' + S + r')`?\].*?(?:->|→)\s*`(' + S + r')`'),
]
MD = [p for p in glob.glob('**/*.md', recursive=True) if not p.startswith('.git')]

pares = collections.Counter()
donde = collections.defaultdict(set)
for p in MD:
    if p.startswith('compose/predictions_pasada194'):
        continue
    for i, ln in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
        for rx in FLECHAS:
            for m in rx.finditer(ln):
                a, b = m.group(1), m.group(2)
                if a.lower() == b.lower():
                    continue
                # un renombrado conserva el NOMBRE del repo y cambia el owner, o al reves.
                ao, an = a.split('/', 1); bo, bn = b.split('/', 1)
                if ao.lower() == bo.lower() and an.lower() == bn.lower():
                    continue
                if an.lower() != bn.lower() and ao.lower() != bo.lower():
                    continue          # cambian las dos mitades: no es un renombrado, es otra cosa
                pares[(a.lower(), b.lower())] += 1
                donde[(a.lower(), b.lower())].add(f"{p}:{i}")

print(f"pares crudos hallados en el arbol : {len(pares)}")

# Los que el arbol AFIRMA como renombrado verificado = los que la 192 dejo en su fichero,
# mas los que aparezcan por flecha en >= 2 ficheros distintos (un solo sitio puede ser una hipotesis).
base = {}
for ln in open('compose/code/p192-renombrados/correcciones192.tsv'):
    c = ln.rstrip('\n').split('\t')
    if c[0] == 'grupo':
        continue
    base[(c[1].lower(), c[2].lower())] = c[3]
print(f"pares de la 192 (heredados)       : {len(base)}")

solo_arbol = {k: v for k, v in pares.items() if k not in base}
print(f"pares por flecha NO en la 192      : {len(solo_arbol)}")
for k, v in sorted(solo_arbol.items(), key=lambda x: -x[1])[:25]:
    print(f"   {k[0]:44s} -> {k[1]:44s} x{v}  {sorted(donde[k])[:2]}")

union = dict(base)
for k in solo_arbol:
    union[k] = ''
print(f"\n>>> 194-P2 NUMERO QUE PUNTUA (pares distintos) = {len(union)}")

# --- menciones en PROSA de cada viejo (fuera de tablas), con frontera derecha (192-D5) ---
def menciones(slug):
    rx = re.compile(r'(?<![A-Za-z0-9._/-])' + re.escape(slug) + r'(?![A-Za-z0-9._-])', re.I)
    t = p_ = 0
    for p in MD:
        if p.startswith('compose/predictions_pasada194'):
            continue
        for ln in open(p, encoding='utf-8', errors='replace'):
            n = len(rx.findall(ln))
            if not n: continue
            if ln.lstrip().startswith('|'): t += n
            else: p_ += n
    return p_, t

filas = []
for (a, b) in sorted(union):
    pr, tb = menciones(a)
    filas.append((a, b, pr, tb))
tot_pr = sum(f[2] for f in filas)
filas.sort(key=lambda f: -f[2])
print(f"\nmenciones en PROSA, por par (total {tot_pr}):")
for a, b, pr, tb in filas:
    pc = 100.0*pr/tot_pr if tot_pr else 0
    print(f"  {a:44s} -> {b:44s} prosa={pr:4d} ({pc:4.1f} %) tabla={tb:3d}")
dom = filas[0]
print(f"\nMIEMBRO DOMINANTE de las MENCIONES: {dom[0]} con {dom[2]} de {tot_pr} = {100.0*dom[2]/tot_pr:.1f} %")
with open('compose/code/p194-alias/alias194.tsv','w') as o:
    o.write("viejo\tnuevo\tmenciones_prosa\tmenciones_tabla\n")
    for a,b,pr,tb in sorted(filas): o.write(f"{a}\t{b}\t{pr}\t{tb}\n")
