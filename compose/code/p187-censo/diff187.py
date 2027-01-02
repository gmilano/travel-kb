#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 187 -- reconstruye el CONJUNTO DE PRUEBA que `186-D6` mandaba publicar
y la nominacion 4 dio por existente. Re-CORRE los dos patrones HOY (`186-D3`):
leer los TSV commiteados seria leer numeros de linea caducos.
"""
import os, re, collections
RAIZ = '/home/user/travel-kb'
CC_184 = re.compile(r'^CC-?(?:BY|0)(?:[-_][A-Za-z0-9.]+)*$', re.I)
CC_186 = re.compile(r'^CC[-_ ]?(?:BY|0)(?:[-_ ][A-Za-z0-9.]+)*$', re.I)

def celdas():
    for dp, dn, fn in os.walk(RAIZ):
        if '.git' in dp.split(os.sep): continue
        for f in fn:
            if not f.endswith('.md'): continue
            ruta = os.path.join(dp, f)
            rel = os.path.relpath(ruta, RAIZ)
            for i, l in enumerate(open(ruta, encoding='utf-8', errors='replace')):
                s = l.strip()
                if not (s.startswith('|') and s.count('|') >= 2): continue
                for c in s.strip('|').split('|'):
                    v = re.sub(r'\*\*|__|`|<br>', '', c).strip().strip('.,;:').strip()
                    if v: yield rel, i+1, v

c184, c186 = [], []
for rel, ln, v in celdas():
    if CC_184.match(v): c184.append((rel, ln, v))
    if CC_186.match(v): c186.append((rel, ln, v))

print("=== RE-CORRIDO HOY (186-D3), no leido del TSV commiteado ===")
print("  patron 184 (sin espacio) :", len(c184))
print("  patron 186 (con espacio) :", len(c186))
print("  diferencia               :", len(c186) - len(c184))

k184 = set(c184)
nuevas = [x for x in c186 if x not in k184]
print("  celdas NUEVAS del ensanchado:", len(nuevas))
print()
print("=== EL CONJUNTO DE PRUEBA, ENTERO (lo que 186-D6 mando publicar) ===")
for rel, ln, v in sorted(nuevas):
    print("  %-46s:%-6s %s" % (rel, ln, v))
