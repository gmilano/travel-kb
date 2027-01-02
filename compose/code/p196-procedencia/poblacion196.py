#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DENOMINADOR de `194-P3` (nominacion 5 de la 193). CERO RED.
Construye la poblacion de CUERPOS locales distintos y cuenta cuantos NO resuelven
familia por TITULO. Ese recuento es el DENOMINADOR y se mide ANTES de sellar.
El numero que la cota predice (cuantos de esos SI resuelven por CLAUSULA) NO se mide aqui.
"""
import os, re, sys, subprocess, hashlib, json, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

dirs = []
for root, ds, fs in os.walk('compose'):
    for d in ds:
        if d.startswith('cuerpos'):
            dirs.append(os.path.join(root, d))
dirs.sort()

# slug -> (pass_number, path).  Se queda la version de la pasada MAS ALTA.
def pase(p):
    m = re.search(r'/p(\d+)-', p) or re.search(r'pasada(\d+)', p)
    return int(m.group(1)) if m else 0

porslug = {}
for d in dirs:
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        if not os.path.isfile(p):
            continue
        if f.startswith('.'):
            continue
        prev = porslug.get(f)
        if prev is None or pase(p) >= prev[0]:
            porslug[f] = (pase(p), p)

print(f"directorios de cuerpos        : {len(dirs)}")
print(f"ficheros totales              : {sum(len(os.listdir(d)) for d in dirs)}")
print(f"slugs DISTINTOS (por nombre)  : {len(porslug)}")

hashes = collections.Counter()
for f,(n,p) in porslug.items():
    hashes[hashlib.md5(open(p,'rb').read()).hexdigest()] += 1
print(f"contenidos distintos entre ellos: {len(hashes)}")

with open('compose/code/p196-procedencia/poblacion196.tsv','w') as out:
    for f,(n,p) in sorted(porslug.items()):
        out.write(f"{f}\t{n}\t{p}\n")
print("escrito compose/code/p196-procedencia/poblacion196.tsv")
