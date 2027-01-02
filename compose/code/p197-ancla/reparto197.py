#!/usr/bin/env python3
# pasada 197 -- PRE-SELLO. Reparto por fichero de los loci del indice 195:
# cuantos apuntan a cada fichero y cuantos de esos estan rotos.
# Pregunta nueva: 722 es un DESFASE o es un TECHO (todos los loci de los dos que prependen)?
# CERO RED.  191-D5: cd al toplevel.
import subprocess, os, re, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
filas = [l.split('\t') for l in open('compose/code/p195-indice/entidades195.tsv',encoding='utf-8').read().splitlines()[1:]]
cache = {}
def L(f):
    if f not in cache: cache[f] = open(f,encoding='utf-8').read().splitlines()
    return cache[f]
def norm(s):
    s = re.sub(r'[*`_~\[\]]','',s)
    return re.sub(r'\s+',' ',s).lower()
tot = collections.Counter(); malo = collections.Counter()
for clase, ent, ap, primero, ultimo in filas:
    f, n = primero.rsplit(':',1); n = int(n); ls = L(f); tot[f] += 1
    if not (1 <= n <= len(ls)) or norm(ent) not in norm(ls[n-1]): malo[f] += 1
print(f"{'fichero':28s} {'loci':>6s} {'rotos':>6s} {'%':>7s}  veredicto")
for f in sorted(tot, key=lambda x: -tot[x]):
    pct = malo[f]/tot[f]*100
    v = 'SATURADO (todos rotos)' if malo[f]==tot[f] and tot[f]>0 else ('limpio' if malo[f]==0 else 'parcial')
    print(f"{f:28s} {tot[f]:6d} {malo[f]:6d} {pct:6.1f}%  {v}")
print(f"\nTOTALES loci={sum(tot.values())} rotos={sum(malo.values())}")
print("FIN")
