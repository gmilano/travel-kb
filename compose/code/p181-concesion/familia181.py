#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""181-P4 -- clasifica la FAMILIA de concesion de los ficheros hallados.
Resuelve PRIMERO una familia NOMBRADA (89-D3 de retail: el aviso «All rights reserved»
de una BSD hacia llamar PROPIETARIA a la OpenLDAP Public License).
Incluye grafias es/pt, que es la nominacion 2 abierta de retail."""
import os, re, collections
D = os.path.dirname(os.path.abspath(__file__))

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
    # familias es/pt -- nominacion 2 de retail, abierta; aqui se cablean
    ('PROPIETARIA-es',  r'PROPIETARI[OA]|TODOS LOS DERECHOS RESERVADOS|Licencia P[uú]blica General|Licen[cç]a P[uú]blica Geral'),
    ('PROPIETARIA',    r'All rights reserved|Proprietary|proprietary|CONFIDENTIAL'),
]
NO_COMERCIAL = re.compile(r'NonCommercial|non-commercial|not for commercial|NC 4\.0|no comercial', re.I)

def familia(t):
    for nom, pat in FAMILIAS:
        if re.search(pat, t, re.I | re.M):
            return nom
    return 'UNKNOWN'

filas, cnt, nc = [], collections.Counter(), []
for l in open(os.path.join(D, 'concesion181.tsv'), encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if len(p) < 5:
        continue
    slug, rama, graf, by, cuerpo = p[0], p[1], p[2], p[3], p[4]
    if graf == 'SIN_FICHERO':
        cnt['SIN_FICHERO'] += 1
        filas.append((slug, rama, graf, by, 'SIN_FICHERO'))
        continue
    f = familia(cuerpo)
    cnt[f] += 1
    if NO_COMERCIAL.search(cuerpo):
        nc.append((slug, graf, by, cuerpo[:90]))
    filas.append((slug, rama, graf, by, f))

with open(os.path.join(D, 'familia181.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('slug\trama\tgrafia\tbytes\tfamilia\n')
    for r in filas:
        fh.write('\t'.join(map(str, r)) + '\n')

print('== FAMILIAS ==')
for k, v in cnt.most_common():
    print('  %-16s %3d' % (k, v))
print('\n== NO COMERCIALES (prohiben facturar) ==')
for s in nc:
    print('  %-46s %-12s %6s B  %s' % s)
print('\n  total no comerciales: %d' % len(nc))
