#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""182-P1 -- los DOS BRAZOS contra el mismo patron de oro (familia181.tsv).

  Brazo A = clasificador ORIGINAL (familia181.py) sobre los cuerpos INTEGROS.
  Brazo B = clasificador ARREGLADO (clasifica182.py) sobre los MISMOS prefijos de 160 car.

ACIERTO sellado si A > B  =>  manda la ENTRADA truncada.
REFUTADA    si B >= A     =>  mandan las ramas del `if`, y la nominacion 3 tenia razon.

Brazo C (fuera de cota, es el entregable): arreglado + integro.
"""
import os, re, sys, collections, json
D = os.path.dirname(os.path.abspath(__file__))
CUERPOS = '/tmp/claude-0/-home-user-globant-kb/6a1f7139-2891-564c-8dc1-07355baac922/scratchpad/cuerpos182'
sys.path.insert(0, D)
from clasifica182 import clasifica as clasifica_arreglado

# --- clasificador ORIGINAL, copiado VERBATIM de familia181.py (no se toca) --------------
FAMILIAS = [
    ('MIT',            r'\bMIT License\b|Permission is hereby granted, free of charge'),
    ('Apache-2.0',     r'Apache License\s*,?\s*Version 2\.0|apache\.org/licenses/LICENSE-2\.0'),
    ('BSD',            r'\bBSD\b|Redistribution and use in source and binary forms'),
    ('GPL-3.0',        r'GNU GENERAL PUBLIC LICENSE\s*Version 3|GNU General Public License.{0,40}version 3'),
    ('AGPL-3.0',       r'GNU AFFERO GENERAL PUBLIC LICENSE'),
    ('LGPL',           r'GNU LESSER GENERAL PUBLIC LICENSE'),
    ('GPL-2.0',        r'GNU GENERAL PUBLIC LICENSE\s*Version 2'),
    ('MPL-2.0',        r'Mozilla Public License'),
    ('EUPL',           r'European Union Public Licence|EUPL'),
    ('ISC',            r'\bISC License\b'),
    ('Unlicense',      r'\bUnlicense\b|This is free and unencumbered software'),
    ('CC0-1.0',        r'CC0 1\.0|Creative Commons Zero'),
    ('CC-BY-NC',       r'Attribution-NonCommercial|CC BY-NC'),
    ('CC-BY-SA',       r'Attribution-ShareAlike'),
    ('CC-BY',          r'Creative Commons Attribution'),
    ('OFL',            r'SIL OPEN FONT LICENSE'),
    ('PLANTILLA',      r'^\s*(YEAR|COPYRIGHT HOLDER)\s*:'),
    ('PROPIETARIA-es',  r'PROPIETARI[OA]|TODOS LOS DERECHOS RESERVADOS|Licencia P[uú]blica General|Licen[cç]a P[uú]blica Geral'),
    ('PROPIETARIA',    r'All rights reserved|Proprietary|proprietary|CONFIDENTIAL'),
]
def clasifica_original(t):
    for nom, pat in FAMILIAS:
        if re.search(pat, t, re.I | re.M):
            return nom, ''
    return 'UNKNOWN', ''

# --- patron de oro: lo PUBLICADO por la 181 --------------------------------------------
oro = {}
for l in open(os.path.join(D, '..', 'p181-concesion', 'familia181.tsv'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) >= 5 and p[0] != 'slug':
        oro[p[0]] = p[4]

# --- prefijos de 160 caracteres, tal como la 181 los guardo ------------------------------
prefijo = {}
for l in open(os.path.join(D, '..', 'p181-concesion', 'concesion181.tsv'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) >= 5 and p[2] != 'SIN_FICHERO':
        prefijo[p[0]] = p[4]

filas, cA, cB, cC = [], 0, 0, 0
detA, detB = [], []
for fn in sorted(os.listdir(CUERPOS)):
    if not fn.endswith('.txt'):
        continue
    slug = fn[:-4].replace('@', '/')
    t = open(os.path.join(CUERPOS, fn), encoding='utf-8', errors='replace').read()
    if slug not in oro or slug not in prefijo:
        continue
    o = oro[slug]
    a, _  = clasifica_original(t)              # A: original + integro
    b, _  = clasifica_arreglado(prefijo[slug]) # B: arreglado + prefijo
    c, ev = clasifica_arreglado(t)             # C: arreglado + integro  (entregable)
    if a != o: cA += 1; detA.append((slug, o, a))
    if b != o: cB += 1; detB.append((slug, o, b))
    if c != o: cC += 1
    filas.append((slug, len(t.encode('utf-8')), o, a, b, c, ev))

with open(os.path.join(D, 'brazos182.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('slug\tbytes_integro\toro_181\tA_orig_integro\tB_arreglado_prefijo\tC_arreglado_integro\tevidencia_C\n')
    for r in filas:
        fh.write('\t'.join(map(str, r)) + '\n')

n = len(filas)
print('== 182-P1 -- DOS BRAZOS, n = %d cuerpos integros ==' % n)
print()
print('  Brazo A  (ORIGINAL  + cuerpo INTEGRO)  cambia %3d de %d veredictos  (%.1f %%)' % (cA, n, 100.0*cA/n))
print('  Brazo B  (ARREGLADO + prefijo 160 c.)  cambia %3d de %d veredictos  (%.1f %%)' % (cB, n, 100.0*cB/n))
print('  ---')
print('  Brazo C  (ARREGLADO + cuerpo INTEGRO)  cambia %3d de %d veredictos  (%.1f %%)   [fuera de cota]' % (cC, n, 100.0*cC/n))
print()
print('  VEREDICTO SELLADO: A %s B  =>  %s' % ('>' if cA > cB else ('==' if cA == cB else '<'),
      'ACIERTO (manda la ENTRADA)' if cA > cB else 'REFUTADA (mandan las ramas del if)'))
print()
print('== detalle brazo A (original + integro): %d cambios ==' % cA)
for s, o, a in detA:
    print('  %-46s %-16s -> %s' % (s, o, a))
print()
print('== detalle brazo B (arreglado + prefijo): %d cambios ==' % cB)
for s, o, b in detB:
    print('  %-46s %-16s -> %s' % (s, o, b))
