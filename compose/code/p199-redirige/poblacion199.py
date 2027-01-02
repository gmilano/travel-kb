#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""199-P1 POBLACION: slugs a los que esta KB NIEGA LA EXISTENCIA DEL NOMBRE.
Guarda anti-`89-D7` (un valor con FORMA de slug no es un slug).  CERO RED.
R4 (`422`) queda FUERA a proposito: `422` es la firma del INDICE de busqueda,
no una negacion del nombre (firma de renombre, `89-P3` de retail)."""
import os,re,subprocess,collections,json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT=['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
      'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
RED={'R1_no_existe':re.compile(r'no\s+existe',re.I),
     'R2_ninguna_rama':re.compile(r'ninguna\s+rama\s+resuelve',re.I),
     'R3_no_resuelve':re.compile(r'NO\s+RESUELVE',re.I)}
URL=re.compile(r'github\.com/([A-Za-z0-9][\w.-]{0,38})/([A-Za-z0-9][\w.-]{0,60})')
BT =re.compile(r'`([A-Za-z0-9][\w.-]{0,38})/([A-Za-z0-9][\w.-]{0,60})`')
NEG_OWNER={'search','api','repos','orgs','users','github.com','www','raw','master','main','n','owner','erp'}
NEG_REPO ={'repositories','crm','name','license','licence','d'}
EXT=re.compile(r'\.(md|py|sh|tsv|json|log|txt|yml|yaml|csv)$',re.I)
# Controles NEGATIVOS INVENTADOS por pasadas anteriores: no son hallazgos, son andamios
INVENTADOS=re.compile(r'(zzz-|no-existe|noexiste|doesnotexist|control-inventado|no-such-repo|^acme/repo$|thisrepo/)',re.I)
def ok(o,r):
    if o.lower() in NEG_OWNER or r.lower() in NEG_REPO: return False
    if EXT.search(r): return False
    if re.fullmatch(r'\d+',o) or re.fullmatch(r'\d+',r): return False
    if not re.search(r'[A-Za-z]',o) or not re.search(r'[A-Za-z]',r): return False
    return True
loci=collections.defaultdict(set); redac=collections.defaultdict(set)
for f in CONT:
    for i,ln in enumerate(open(f,encoding='utf-8',errors='replace').read().splitlines(),1):
        w=[k for k,r in RED.items() if r.search(ln)]
        if not w: continue
        for m in list(URL.finditer(ln))+list(BT.finditer(ln)):
            o,r=m.group(1),m.group(2)
            if not ok(o,r): continue
            s=f'{o}/{r}'.lower(); loci[s].add(f'{f}:{i}'); redac[s].update(w)
inv=sorted(s for s in loci if INVENTADOS.search(s))
sel=sorted((s for s in loci if len(loci[s])>=2 and not INVENTADOS.search(s)), key=lambda s:-len(loci[s]))
print(f"slugs con negacion de NOMBRE (R1/R2/R3), tras guarda : {len(loci)}")
print(f"  de ellos, controles INVENTADOS por pasadas previas  : {len(inv)}  -> {inv}")
print(f"POBLACION SELLADA (>=2 loci, sin inventados)          : {len(sel)}")
print(f"  loci que cubre                                      : {sum(len(loci[s]) for s in sel)}")
print("\n== la poblacion, en orden ==")
for s in sel: print(f"  {len(loci[s]):3d}  {s:58s} {','.join(sorted(redac[s]))}")
json.dump({'poblacion':sel,'loci':{s:sorted(loci[s]) for s in sel},
           'inventados':inv,'redacciones':{s:sorted(redac[s]) for s in sel}},
          open('compose/code/p199-redirige/poblacion199.json','w'),indent=1,ensure_ascii=False)
print("\nFIN")
