#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P6, adjudicacion: de las citas NO_SOPORTADA, cual es el DESFASE real?
Para cada cita rota se busca el token en TODO el fichero citado y se mide la distancia
a la linea citada.  Si el desfase tiene una MODA, la cita no es ruido del extractor:
es un desplazamiento sistematico.  CERO RED."""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
PREP = {'agents/trending.md','repos/trending.md'}
cita  = re.compile(r'((?:agents|repos|verticals|intel|compose)/[A-Za-z0-9_./-]+\.md):(\d+)')
tok_bt = re.compile(r'`([^`]{3,60})`'); tok_gu = re.compile(r'\u00ab([^\u00bb]{3,80})\u00bb')
def norm(s):
    s = re.sub(r'[*`_~\[\]\u00ab\u00bb]','',s); return re.sub(r'\s+',' ',s).lower()
def tokens(ln):
    out=[]
    for t in tok_bt.findall(ln)+tok_gu.findall(ln):
        t=t.strip()
        if cita.search(t) or re.fullmatch(r'\d{2,3}-[PDGFR]\d+',t) or re.fullmatch(r'Patr\u00f3n \d+|Receta [\w-]+',t): continue
        if len(t)>=3: out.append(t)
    return out
L = {f: open(f,encoding='utf-8',errors='replace').read().splitlines() for f in CONT}
N = {f: [norm(x) for x in L[f]] for f in CONT}
desf = {'PREPENDE': collections.Counter(), 'APENDA': collections.Counter()}
nohay = collections.Counter(); ej = collections.defaultdict(list)
for o in CONT:
    for i, ln in enumerate(L[o],1):
        for dest, n in cita.findall(ln):
            if dest not in CONT: continue
            g = 'PREPENDE' if dest in PREP else 'APENDA'
            tk = tokens(ln)
            if not tk: continue
            nn = int(n); ls = N[dest]
            if 1 <= nn <= len(ls) and any(norm(t) in ls[nn-1] for t in tk): continue   # SOPORTADA
            # buscar el token mas especifico (el mas largo) en todo el fichero
            best = None
            for t in sorted(tk, key=len, reverse=True):
                hits = [k+1 for k,x in enumerate(ls) if norm(t) in x]
                if hits:
                    best = min(hits, key=lambda h: abs(h-nn)); break
            if best is None: nohay[g] += 1
            else:
                d = best - nn; desf[g][d] += 1
                if len(ej[(g,d)]) < 3: ej[(g,d)].append(f"{o}:{i} -> {dest}:{nn} (real {best})")
for g in ('APENDA','PREPENDE'):
    tot = sum(desf[g].values())
    print(f"\n=== {g}: {tot} citas rotas con el token localizable en el fichero  (+ {nohay[g]} sin localizar) ===")
    print(f"{'desfase':>9s} {'n':>5s}  {'%':>6s}")
    for d, c in desf[g].most_common(10):
        print(f"{d:+9d} {c:5d}  {c/tot*100:5.1f}%")
    moda, cm = desf[g].most_common(1)[0]
    print(f"  MODA = {moda:+d}  con {cm} de {tot} ({cm/tot*100:.1f} %)")
    for e in ej[(g,moda)]: print(f"    ej: {e}")
print("\nFIN")
