#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`194-P4`: marcar los 8 archivados NUEVOS en su fila. CERO RED.
`192-D5`/`Patron 507`: se APENDA a la ultima celda, NO se sustituye nada.
`193-D5`: se verifica que solo cambian las lineas previstas y que el numero de celdas no cambia.
"""
import os, re, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
P='repos/foundations.md'
objetivo = {}
for l in open('compose/code/p194-archivados/nuevos194_final.tsv'):
    c=l.rstrip('\n').split('\t')
    if c[0]=='slug': continue
    if int(c[3])>0: objetivo[int(c[3])] = (c[0], c[1][:10])

L = open(P, encoding='utf-8').read().splitlines(keepends=True)
cambiadas, saltadas = [], []
for ln, (slug, push) in sorted(objetivo.items()):
    i = ln-1
    orig = L[i]
    if not orig.lstrip().startswith('|'):
        saltadas.append((ln, slug, 'no es fila de tabla')); continue
    if re.search(r'(?<![A-Za-z0-9._/-])'+re.escape(slug)+r'(?![A-Za-z0-9._-])', orig, re.I) is None:
        saltadas.append((ln, slug, 'el slug no esta en esa linea')); continue
    cel_antes = orig.rstrip('\n').count('|')
    marca = f" 🔴 **ARCHIVADO** (`.archived=true`, verificado 2027-01-02, pasada 194; último push {push})"
    nueva = re.sub(r'\s*\|\s*$', marca + ' |', orig.rstrip('\n')) + '\n'
    cel_desp = nueva.rstrip('\n').count('|')
    assert cel_desp == cel_antes, f"CELDAS CAMBIADAS en {ln}: {cel_antes}->{cel_desp}"
    L[i] = nueva
    cambiadas.append((ln, slug))
open(P,'w',encoding='utf-8').writelines(L)
print(f"filas marcadas : {len(cambiadas)}")
for ln,s in cambiadas: print(f"  {P}:{ln}  {s}")
if saltadas:
    print(f"saltadas: {len(saltadas)}")
    for ln,s,r in saltadas: print(f"  {ln} {s}: {r}")
