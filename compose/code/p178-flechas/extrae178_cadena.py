#!/usr/bin/env python3
"""pasada 178 -- 178-D1. extrae178.py usaba re.finditer, que NO solapa: en una CADENA
`A -> B -> C` el escaneo reanuda DESPUES de B, asi que el par `B -> C` nunca se emite.
Por eso la DEF B perdia `manasshete/checkout-auditor -> anthonyrodrigues443/unticked`,
que el corpus escribe como cadena de tres (agents/top.md:11451, patterns.md:21814,
trends.md:32293, 33725). Arreglo: lookahead, que no consume el lado derecho."""
import re, os
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md",
            "README.md"]
LIMPIA = re.compile(r'[`*_]')
TOK = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*'
PAR = re.compile(r'(' + TOK + r')\s*(?:→|->)\s*(?=(' + TOK + r'))')   # lookahead: NO consume
crudas=[]
for f in FICHEROS:
    if not os.path.exists(f): continue
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in PAR.finditer(LIMPIA.sub('',l)):
            crudas.append((f,i,m.group(1),m.group(2)))
pares = sorted({(a,b) for _,_,a,b in crudas})
with open('compose/code/p178-flechas/pares_unicos178_cadena.tsv','w',encoding='utf-8') as o:
    for a,b in pares: o.write(f'{a}\t{b}\n')
print(f'DEF B con solape: {len(crudas)} ocurrencias, {len(pares)} pares unicos')
print(f'  sin solape eran: 98 ocurrencias, 46 pares  =>  +{len(pares)-46} pares recuperados')
viejo = {tuple(l.split("\t")) for l in open('compose/code/p178-flechas/pares_unicos178.tsv',encoding='utf-8').read().splitlines() if l}
for p in sorted(set(pares)-viejo): print(f'  RECUPERADO: {p[0]} -> {p[1]}')
