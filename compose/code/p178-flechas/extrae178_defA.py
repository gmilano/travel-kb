#!/usr/bin/env python3
"""pasada 178 -- 178-P4, DEFINICION A: la de la 175, reconstruida por ingenieria inversa
de flechas_crudas.tsv (que contiene `1073/2009 -> 5`, `2018/2019 -> borrar`, `2024/1258 -> 6`:
=> el lado DERECHO no se exigia slug; solo el IZQUIERDO lleva barra).
Sin esto, comparar 98 contra 121 seria comparar DOS INSTRUMENTOS, no dos corpus (89-D5)."""
import re, os
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md",
            "README.md"]
LIMPIA = re.compile(r'[`*_]')
IZQ = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*'
DER = r'[^\s|]+'                      # CUALQUIER token no vacio, como la 175
PAR = re.compile(r'(' + IZQ + r')\s*(?:→|->)\s*(' + DER + r')')
crudas=[]
for f in FICHEROS:
    if not os.path.exists(f): continue
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        for m in PAR.finditer(LIMPIA.sub('',l)):
            crudas.append((f,i,m.group(1),m.group(2)))
with open('compose/code/p178-flechas/flechas_crudas178_defA.tsv','w',encoding='utf-8') as o:
    o.write('fichero\tlinea\tizq\tder\n')
    for f,i,a,b in crudas: o.write(f'{f}\t{i}\t{a}\t{b}\n')
print(f'DEF A (la de la 175) sobre el CORPUS ENTERO: {len(crudas)} flechas crudas')
print(f'  la 175 publico 121  =>  delta {len(crudas)-121:+d}')
der_no_slug = [c for c in crudas if '/' not in c[3]]
print(f'  de ellas, lado DERECHO sin barra (no puede ser repo): {len(der_no_slug)} '
      f'({100*len(der_no_slug)/len(crudas):.1f} %)')
print('  muestra de basura que DEF A admite y DEF B descarta:')
for f,i,a,b in der_no_slug[:8]: print(f'    {f}:{i}  {a} -> {b}')
