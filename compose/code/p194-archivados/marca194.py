#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`194-P4`: separar archivados YA MARCADOS de los NUEVOS. CERO RED.
193-D8: no consumir la salida sin FIN en su log -- comprobado abajo.
192-D5: frontera derecha en todo patron de slug.
"""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
log = open('compose/code/p194-archivados/barrido194.log').read()
assert re.search(r'^FIN n=869', log, re.M), "el log NO cierra con FIN -- no se consume (193-D8)"
print("log cierra con FIN n=869: la salida es consumible\n")

arch = []
for l in open('compose/code/p194-archivados/archived194.tsv'):
    c = l.rstrip('\n').split('\t')
    if c[0] == 'DATO' and len(c) > 2 and c[2] == 'true':
        arch.append((c[1], c[3] if len(c) > 3 else '-', c[4] if len(c) > 4 else '-'))
print(f"archivados en el resto de 869: {len(arch)}")

texto = open('repos/foundations.md', encoding='utf-8').read().splitlines()
MARCA = re.compile(r'ARCHIVAD|archivad', re.I)
ya, nuevos = [], []
for slug, push, lic in arch:
    rx = re.compile(r'(?<![A-Za-z0-9._/-])' + re.escape(slug) + r'(?![A-Za-z0-9._-])', re.I)
    filas = [(i+1, ln) for i, ln in enumerate(texto) if rx.search(ln) and ln.lstrip().startswith('|')]
    marcada = any(MARCA.search(ln) for _, ln in filas)
    (ya if marcada else nuevos).append((slug, push, lic, filas[0][0] if filas else 0, len(filas)))

print(f"  YA marcados en su propia fila : {len(ya)}")
print(f"  NUEVOS (sin marca)            : {len(nuevos)}   <=== el numero HONESTO")
print(f"  sin fila de tabla             : {sum(1 for x in nuevos if x[3]==0)}")
print("\n--- los NUEVOS, con linea de su fila ---")
for s, p, lic, ln, n in sorted(nuevos, key=lambda x: -x[4]):
    print(f"  repos/foundations.md:{ln:<6} {s:48s} push={p[:10]} lic={lic} filas={n}")
with open('compose/code/p194-archivados/nuevos194.tsv','w') as o:
    o.write("slug\tpushed_at\tspdx\tlinea\tfilas\n")
    for s,p,lic,ln,n in sorted(nuevos): o.write(f"{s}\t{p}\t{lic}\t{ln}\t{n}\n")
with open('compose/code/p194-archivados/yamarcados194.tsv','w') as o:
    o.write("slug\tpushed_at\tspdx\tlinea\tfilas\n")
    for s,p,lic,ln,n in sorted(ya): o.write(f"{s}\t{p}\t{lic}\t{ln}\t{n}\n")

# --- la COMPARATIVA SELLADA: tasa del subconjunto de 300 contra tasa del resto ---
t193 = [l.rstrip('\n').split('\t') for l in open('compose/code/p193-archivados/archived193.tsv')]
d193 = [c for c in t193 if c[0]=='DATO']
a193 = [c for c in d193 if len(c)>2 and c[2]=='true']
d194 = 843
print(f"\n--- comparativa sellada ---")
print(f"  subconjunto 300 (pasada 193): {len(a193)}/{len(d193)} = {100.0*len(a193)/len(d193):.2f} %")
print(f"  resto 869      (pasada 194): {len(arch)}/{d194} = {100.0*len(arch)/d194:.2f} %")
dif = abs(100.0*len(a193)/len(d193) - 100.0*len(arch)/d194)
print(f"  diferencia: {dif:.2f} puntos  (umbral sellado: 3 puntos)")
print(f"  => el head -300 {'NO ERA' if dif>3 else 'ERA'} un muestreo neutral")
print(f"\n>>> 194-P4 NUMERO QUE PUNTUA (total sobre los 1.169) = {len(a193)} + {len(arch)} = {len(a193)+len(arch)}")
