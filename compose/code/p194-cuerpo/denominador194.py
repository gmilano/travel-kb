#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DENOMINADOR de `194-P3`. CERO RED. Se ejecuta ANTES de sellar.
La LINEA BASE es el canal CABECERA de `p169-cabecera/lector_cabecera169_v2.py`,
copiado LITERAL (`192-D6`: el clasificador de la medida final es el MISMO que el de
la linea base; aqui la medida final ANADE el canal CLAUSULA y NO toca CABECERA).
Cuenta cuantos cuerpos de la poblacion NO resuelven familia por TITULO.
"""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

# ---- copiado LITERAL de lector_cabecera169_v2.py ----
TITULOS = [
 (r'european union public licence','EUPL'),(r'gnu affero general public license','AGPL'),
 (r'gnu lesser general public license','LGPL'),(r'gnu general public license','GPL'),
 (r'mozilla public license','MPL'),(r'eclipse public license','EPL'),
 (r'apache license','Apache'),(r'\bmit license\b','MIT'),(r'\bisc license\b','ISC'),
 (r'open software license','OSL'),(r'academic free license','AFL'),
 (r'\bthe unlicense\b','Unlicense'),(r'creative commons','CC'),(r'polyform','PolyForm'),
 (r'w3c software and document license','W3C'),(r'boost software license','BSL'),
]
def plano(p):
    return re.sub(r'\s+',' ',open(p,'rb').read().decode('utf-8','replace')).strip()
# ---- fin de la copia literal ----

pob = [l.rstrip('\n').split('\t') for l in open('compose/code/p194-cuerpo/poblacion194.tsv')]
print(f"poblacion                      : {len(pob)}")

sin_titulo, con_titulo, vacios = [], 0, 0
for slug, n, path in pob:
    t = plano(path)
    if len(t) == 0:
        vacios += 1
        sin_titulo.append((slug, path, 0))
        continue
    cab = t.lower()[:400]
    if any(re.search(pat, cab) for pat, _ in TITULOS):
        con_titulo += 1
    else:
        sin_titulo.append((slug, path, len(t)))

print(f"resuelven por TITULO (CABECERA): {con_titulo}")
print(f"NO resuelven por titulo        : {len(sin_titulo)}   <=== DENOMINADOR de 194-P3")
print(f"  de ellos, ficheros VACIOS    : {vacios}")
with open('compose/code/p194-cuerpo/sin_titulo194.tsv','w') as f:
    for s,p,n in sin_titulo: f.write(f"{s}\t{p}\t{n}\n")
print("escrito compose/code/p194-cuerpo/sin_titulo194.tsv")
