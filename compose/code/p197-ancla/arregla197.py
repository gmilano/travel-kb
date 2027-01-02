#!/usr/bin/env python3
# 197-P1, arreglo: resolver NUMERO primero, ANCLA como respaldo, y entre candidatos de
# ancla elegir el que CONTIENE la entidad (no el primero).  Monotonia: el canal combinado
# no puede resolver MENOS que el mejor de los dos solos; el instrumento ABORTA si lo hace.
import os, re, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
PREP = {'agents/trending.md','repos/trending.md'}; K = 80
def norm(s):
    s = re.sub(r'[*`_~\[\]]','',s); return re.sub(r'\s+',' ',s).lower()
def anc(ln): return re.sub(r'\s+',' ',ln.strip())[:90]
filas = [l.split('\t') for l in open('compose/code/p197-ancla/entidades197.tsv',encoding='utf-8').read().splitlines()[1:]]
base = {f: open(f,encoding='utf-8',errors='replace').read().splitlines() for f in {x[3].rsplit(':',1)[0] for x in filas}}
sim = {f: (['<<prependida>>']*K + ls if f in PREP else ls) for f,ls in base.items()}
IDX = {}
for f, ls in sim.items():
    d = {}
    for i,l in enumerate(ls,1): d.setdefault(anc(l),[]).append(i)
    IDX[f] = d
n_num = n_anc = n_comb = 0
for clase, entidad, ap, locus, ancla_tx, ult in filas:
    f, n = locus.rsplit(':',1); n = int(n); ls = sim[f]
    by_num = 1 <= n <= len(ls) and norm(entidad) in norm(ls[n-1])
    cand = IDX[f].get(ancla_tx, [])
    by_anc = bool(cand) and norm(entidad) in norm(ls[cand[0]-1])          # v1: el PRIMERO
    by_anc2 = any(norm(entidad) in norm(ls[c-1]) for c in cand)            # v2: el que CONTIENE
    n_num += by_num; n_anc += by_anc; n_comb += (by_num or by_anc2)
print(f"sobre {len(filas)} entidades, tras PREPEND simulado de K={K}:")
print(f"  canal NUMERO solo                      : {n_num:5d}  ({n_num/len(filas)*100:.1f} %)")
print(f"  canal ANCLA solo, primer candidato     : {n_anc:5d}  ({n_anc/len(filas)*100:.1f} %)")
print(f"  COMBINADO numero -> ancla-que-contiene : {n_comb:5d}  ({n_comb/len(filas)*100:.1f} %)")
assert n_comb >= max(n_num, n_anc), "MONOTONIA ROTA: el combinado resuelve menos que un canal solo"
print(f"  control de monotonia: {n_comb} >= max({n_num},{n_anc}) OK")
print(f"  irresolubles por el combinado: {len(filas)-n_comb}")
print("\nFIN")
