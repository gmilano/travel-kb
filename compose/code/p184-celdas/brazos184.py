#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 184 -- los CINCO brazos A-E bajo una sola interfaz, sobre el oro de 88.

  A = clasificador ORIGINAL (familia181.py), copiado VERBATIM de brazos182.py
  B = clasifica182 sobre el PREFIJO de 160 caracteres
  C = clasifica182 sobre el cuerpo INTEGRO
  D = clasifica183  (C + las correcciones de 182-D3 / 182-D4)
  E = clasifica183e (D + el arreglo de COMPOSICION)

Control de fidelidad: si la reconstruccion es fiel, A/B/C/D/E reproducen
47/50/58/67/71 de 88, las cifras que la 183 publico en regresion183e.txt y puntuacion183.txt.
"""
import os, re, sys

D183 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'p183-oro')
sys.path.insert(0, os.path.abspath(D183))
import clasifica182 as M_C
import clasifica183 as M_D
import clasifica183e as M_E

CUERPOS = os.path.abspath(os.path.join(D183, 'cuerpos'))

# --- brazo A: clasificador ORIGINAL, copiado VERBATIM de brazos182.py (no se toca) -----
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
def brazo_A(t):
    for nom, pat in FAMILIAS:
        if re.search(pat, t, re.I | re.M):
            return nom
    return 'UNKNOWN'

def brazo_B(t): return M_C.clasifica(t[:160])[0]
def brazo_C(t): return M_C.clasifica(t)[0]
def brazo_D(t): return M_D.clasifica(t)[0]
def brazo_E(t): return M_E.clasifica(t)[0]

BRAZOS = [('A', brazo_A), ('B', brazo_B), ('C', brazo_C), ('D', brazo_D), ('E', brazo_E)]

_idx = None
def cuerpo(slug):
    """Devuelve el cuerpo del slug. El nombre de fichero NO lleva rama en este
    directorio (medido: 'HL7_davinci-pas__LICENSE'), asi que se indexa por prefijo."""
    global _idx
    if _idx is None:
        _idx = {}
        for fn in os.listdir(CUERPOS):
            _idx.setdefault(fn.split('__')[0], fn)
    fn = _idx.get(slug.replace('/', '_'))
    if fn is None:
        return None
    return open(os.path.join(CUERPOS, fn), encoding='utf-8', errors='replace').read()

def carga_oro(*ficheros):
    oro = {}
    for fn in ficheros:
        for i, l in enumerate(open(fn, encoding='utf-8')):
            if i == 0: continue
            f = l.rstrip('\n').split('\t')
            if len(f) >= 2 and f[0]:
                oro[f[0]] = f[1]
    return oro
