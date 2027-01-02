#!/usr/bin/env python3
# 193-P4, desglose: de las 127 apariciones en FILA, cuales son mapa (documentacion) y
# cuales son CATALOGO sin corregir (es decir, la 192 las dejo).
import re, csv, subprocess, os, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
FICHEROS = ['intel/market.md','intel/trends.md','agents/top.md','repos/foundations.md',
            'verticals/solutions.md','compose/patterns.md']
MARCAS = re.compile(r'RENOMBRAD|MISMO[- _]?HEAD|MISMO[- _]?REPO|alias|renombre|sucesor|predecesor|nombre can[oó]nico|fuera de .ndice|retir', re.I)
pares=[(r['viejo_fuera_de_indice'].strip(), r['nuevo_indexado'].strip())
       for r in csv.DictReader(open('compose/code/p192-renombrados/correcciones192.tsv'),delimiter='\t')]
def patron(s): return re.compile(re.escape(s)+r'(?![A-Za-z0-9._-])', re.I)
mapa=catalogo=0; det=[]
for fp in FICHEROS:
    for n,l in enumerate(open(fp,encoding='utf-8'),1):
        if not l.lstrip().startswith('|'): continue
        for v,nu in pares:
            if not patron(v).search(l): continue
            if MARCAS.search(l) or patron(nu).search(l): mapa+=1
            else:
                catalogo+=1; det.append(f"{fp}:{n} {v} -> {nu} :: {l.strip()[:130]}")
print(f"FILAS de mapa/documentacion (correctas): {mapa}")
print(f"FILAS de CATALOGO que AUN citan el muerto: {catalogo}")
json.dump(det,open('compose/code/p193-prosa/filas_catalogo193.json','w'),ensure_ascii=False,indent=1)
for d in det[:12]: print("  ",d)
