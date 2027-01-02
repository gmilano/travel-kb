#!/usr/bin/env python3
# 193-P3: marcar en SU PROPIA FILA los repos con archived==true.
# 192-D5: no tocar la fila cuyo SUJETO es el renombre/registro.  190-D1: frontera derecha.
# No se sustituye NADA: se APENDA un marcador a la ultima celda. Cero riesgo de corrupcion.
import re, subprocess, os, csv
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
FICH='repos/foundations.md'
arch={}
for l in open('compose/code/p193-archivados/archived193.tsv'):
    c=l.rstrip('\n').split('\t')
    if len(c)>=4 and c[0]=='DATO' and c[2]=='true': arch[c[1]]=c[3][:10]
YA=re.compile(r'archivad|deprecad', re.I)
MARCAS=re.compile(r'RENOMBRAD|MISMO[- _]?HEAD|alias|renombre|sucesor|predecesor', re.I)
lineas=open(FICH,encoding='utf-8').read().split('\n')
tocadas=0; saltadas=0
for i,l in enumerate(lineas):
    if not l.lstrip().startswith('|'): continue
    if YA.search(l) or MARCAS.search(l): saltadas+=1 if any(re.search(re.escape(s)+r'(?![A-Za-z0-9._-])',l,re.I) for s in arch) else 0; continue
    for s,fecha in arch.items():
        if re.search(r'github\.com/'+re.escape(s)+r'(?![A-Za-z0-9._-])', l, re.I):
            l=l.rstrip()
            if l.endswith('|'): l=l[:-1].rstrip()
            lineas[i]=l+f" · 🔴 **ARCHIVADO** (`archived:true`, último push {fecha}, pasada 193) |"
            tocadas+=1
            break
open(FICH,'w',encoding='utf-8').write('\n'.join(lineas))
print(f"filas marcadas: {tocadas}   filas saltadas por YA decirlo o ser fila de mapa: {saltadas}")
