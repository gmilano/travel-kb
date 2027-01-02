#!/usr/bin/env python3
# 197-P1, auditoria obligada por Patron 516: los 9 casos en que el ANCLA resuelve PEOR
# que el NUMERO en los seis ficheros que APENDAN.  Extremo a favor => se audita igual.
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
PREP = {'agents/trending.md','repos/trending.md'}
def norm(s):
    s = re.sub(r'[*`_~\[\]]','',s); return re.sub(r'\s+',' ',s).lower()
def anc(ln): return re.sub(r'\s+',' ',ln.strip())[:90]
filas = [l.split('\t') for l in open('compose/code/p197-ancla/entidades197.tsv',encoding='utf-8').read().splitlines()[1:]]
base = {f: open(f,encoding='utf-8',errors='replace').read().splitlines() for f in
        {x[3].rsplit(':',1)[0] for x in filas}}
IDX = {}
for f, ls in base.items():
    d = {}
    for i,l in enumerate(ls,1): d.setdefault(anc(l),[]).append(i)
    IDX[f] = d
fallos = []
for clase, entidad, ap, locus, ancla_tx, ult in filas:
    f, n = locus.rsplit(':',1); n = int(n)
    if f in PREP: continue
    ls = base[f]
    por_num = 1 <= n <= len(ls) and norm(entidad) in norm(ls[n-1])
    cand = IDX[f].get(ancla_tx, [])
    por_anc = bool(cand) and norm(entidad) in norm(ls[cand[0]-1])
    if por_num and not por_anc:
        fallos.append((clase, entidad, locus, len(cand), ancla_tx))
print(f"casos en que el NUMERO acierta y el ANCLA falla (ficheros que APENDAN): {len(fallos)}\n")
dup = collections.Counter()
for clase, ent, locus, ncand, a in fallos:
    dup['ancla duplicada (>1 linea)' if ncand > 1 else ('ancla sin candidatos' if ncand==0 else 'un solo candidato')] += 1
    print(f"  {clase:5s} «{ent[:34]:34s}» {locus:26s} candidatos={ncand}")
    print(f"        ancla=«{a[:78]}»")
print("\ncausa:")
for k,v in dup.most_common(): print(f"  {k}: {v}")
print("\nFIN")
