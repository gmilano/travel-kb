#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 187 -- MEDICION DE POBLACION, corrida ANTES de sellar (`Patron 443`).

Pregunta: la nominacion 1 de la 186 pide escribir en las tres tablas las celdas
donde brazo F coincide con `oro186`. Pero las 24 celdas que la 184 conto como
DEGRADACION (`E_MAS_BASTO`: LGPL-3.0 -> LGPL) ya llevan el identificador COMPLETO
en la tabla. Si brazo F emite LGPL-3.0, la escritura no cambia NADA en ellas.

Esto mide, sin puntuar nada: de las 100 celdas con columna de licencia e
identificador extraible, ¿cuantas CAMBIARIAN DE CONTENIDO al escribir brazo F?

🔴 Motivo de medirlo antes de sellar: `89-P1` de `retail` cumplio su cota al doble
y no midio nada, porque la cota no podia distinguir «mejoro» de «no hizo nada».
"""
import os, re, sys, collections
P184 = '/home/user/travel-kb/compose/code/p184-celdas'
P185 = '/home/user/travel-kb/compose/code/p185-versiones'
P186 = '/home/user/travel-kb/compose/code/p186-oro'
sys.path.insert(0, P184); sys.path.insert(0, P185)
os.chdir(P184)                      # 186-D4 / 89-D2: rutas relativas del instrumento viejo
import brazos184 as B, clasifica185f as F
from celdas184c import elige_col, limpia, normaliza, IDENT, SLUG_RE, ENC_LIC, TABLAS

RAIZ = '/home/user/travel-kb'

# --- oro185 + la capa 186 (leida del TSV adjudicado a mano) ---
oro = B.carga_oro(os.path.join('..','p182-entrada','adjudica182.tsv'),
                  os.path.join('..','p183-oro','oro183.tsv'))
for i,l in enumerate(open('oro184.tsv',encoding='utf-8')):
    if i: f=l.rstrip('\n').split('\t'); oro[f[0]]=f[1]
oro186 = dict(oro)
for i,l in enumerate(open(os.path.join(P186,'oro186.tsv'),encoding='utf-8')):
    if i:
        f=l.rstrip('\n').split('\t')
        if len(f)>=2: oro186[f[0]]=f[1]

cuerpos = {s: B.cuerpo(s) for s in oro186}
verE = {s: B.brazo_E(c) for s,c in cuerpos.items() if c is not None}
verF = {s: F.clasifica(c)[0] for s,c in cuerpos.items() if c is not None}

print("=== POBLACION 187 (declarada, NO se puntua) ===")
print("  cuerpos del oro legibles            :", len(verF))
print("  celdas de oro186 corregidas a mano  :", sum(1 for i,l in enumerate(open(os.path.join(P186,'oro186.tsv'),encoding='utf-8')) if i))

# --- recorrer las tres tablas con el MISMO selector consciente del papel ---
filas = []
for rel in TABLAS:
    ls = open(os.path.join(RAIZ, rel), encoding='utf-8').read().split('\n')
    col = None
    for i, l in enumerate(ls):
        s = l.strip()
        if not (s.startswith('|') and s.count('|') >= 3):
            col = None; continue
        campos = [c for c in s.strip('|').split('|')]
        if set(limpia(''.join(campos))) <= set('-: '):
            continue
        if col is None:
            c2 = elige_col(campos, limpia)
            if c2 is not None and ENC_LIC.search(limpia(''.join(campos))):
                col = c2; continue
        if col is None or col >= len(campos): continue
        m = SLUG_RE.search(s)
        if not m: continue
        slug = m.group(1)
        if slug not in verF: continue
        celda = limpia(campos[col])
        mi = IDENT.search(celda)
        if not mi: continue
        pub = normaliza(mi.group(1))
        filas.append((rel, i+1, slug, celda, pub, normaliza(verE[slug]), normaliza(verF[slug])))

print("  celdas con columna de licencia e identificador extraible:", len(filas))

camb_E = [f for f in filas if f[4] != f[5]]
camb_F = [f for f in filas if f[4] != f[6]]
print()
print("  celdas cuyo identificador PUBLICADO difiere del brazo E :", len(camb_E))
print("  celdas cuyo identificador PUBLICADO difiere del brazo F :", len(camb_F))
print()
print("  🔑 de las 24 que la 184 conto DEGRADACION con E, cuantas cambian con F:")
degr = [f for f in filas if f[4] != f[5] and len(f[4] or '') > len(f[5] or '') and (f[5] or '') in (f[4] or '')]
print("     celdas E_MAS_BASTO detectadas aqui :", len(degr))
print("     de esas, F != publicado            :", sum(1 for f in degr if f[4] != f[6]))
print("     de esas, F == publicado (NO-OP)    :", sum(1 for f in degr if f[4] == f[6]))
print()
print("  --- las celdas que F SI cambiaria (si las hay) ---")
for f in camb_F[:40]:
    print("    %-28s:%-6s %-40s pub=%-14s E=%-12s F=%s" % (f[0], f[1], f[2][:40], f[4], f[5], f[6]))
print("    total:", len(camb_F))
