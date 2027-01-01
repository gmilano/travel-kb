#!/usr/bin/env python3
"""pasada 178 -- 178-P4. Extractor de flechas sobre el CORPUS ENTERO.
La 175 produjo 121 flechas crudas con un extractor que no se conservo; la 177 probo
(177-P6, REFUTADA) que ese conjunto PIERDE pares reales. Aqui se re-extrae desde cero
sobre los 8 ficheros de contenido + README, y se publica el recuento crudo.
NO filtra por forma (87-D1 / 89-D7 / 176-P3: `owner/repo` y `dir/fichero.ext` son la
MISMA FORMA). El filtro de existencia va aparte, en existe178.sh."""
import re, glob, json, os

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md",
            "README.md"]
# limpiar enfasis markdown y backticks, que parten los slugs
LIMPIA = re.compile(r'[`*_]')
# lado = token con exactamente una barra, sin espacios
TOK = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*'
PAR = re.compile(r'(' + TOK + r')\s*(?:→|->)\s*(' + TOK + r')')

crudas = []
for f in FICHEROS:
    if not os.path.exists(f): continue
    for i, linea in enumerate(open(f, encoding='utf-8'), 1):
        l = LIMPIA.sub('', linea)
        for m in PAR.finditer(l):
            crudas.append((f, i, m.group(1), m.group(2)))

with open('compose/code/p178-flechas/flechas_crudas178.tsv','w',encoding='utf-8') as o:
    o.write('fichero\tlinea\tizq\tder\n')
    for f,i,a,b in crudas:
        o.write(f'{f}\t{i}\t{a}\t{b}\n')

pares = sorted({(a,b) for _,_,a,b in crudas})
with open('compose/code/p178-flechas/pares_unicos178.tsv','w',encoding='utf-8') as o:
    for a,b in pares:
        o.write(f'{a}\t{b}\n')

print(f'FLECHAS CRUDAS (ocurrencias): {len(crudas)}')
print(f'PARES UNICOS (izq,der distintos): {len(pares)}')
print(f'LA 175 PUBLICO: 121 crudas  =>  delta {len(crudas)-121:+d}')
por_f = {}
for f,_,_,_ in crudas: por_f[f] = por_f.get(f,0)+1
for f,n in sorted(por_f.items(), key=lambda x:-x[1]): print(f'  {n:5d}  {f}')
