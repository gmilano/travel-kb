#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""181-P4 (segunda vuelta) -- re-clasifica los 36 que la primera vuelta dio UNKNOWN.
El UNKNOWN de la primera vuelta NO era del dato: era de MI instrumento, que clasificaba
sobre los 160 primeros bytes guardados en el TSV. Aqui se lee el CUERPO ENTERO.
Orden: familia NOMBRADA primero (89-D3), y expresion SPDX antes que texto libre."""
import os, re, sys, collections
DIR = '/tmp/p181bodies'

REGLAS = [
    ('SPDX-expr',      r'SPDX-License-Identifier:\s*\(?[^\n]+'),
    ('PolyForm-NC',    r'PolyForm Noncommercial'),
    ('AGPL-3.0',       r'GNU AFFERO GENERAL PUBLIC LICENSE'),
    ('LGPL',           r'GNU LESSER GENERAL PUBLIC LICENSE'),
    ('GPL-3.0',        r'GNU GENERAL PUBLIC LICENSE\s*Version 3|GPL,? v3|GPL v3|GNU GPL'),
    ('GPL-2.0',        r'GNU GENERAL PUBLIC LICENSE\s*Version 2'),
    ('Apache-2.0',     r'Apache License,?\s*Version 2\.0|LICENSE-2\.0'),
    ('MIT',            r'\bMIT License\b|Permission is hereby granted, free of charge'),
    ('BSD',            r'Redistribution and use in source and binary forms'),
    ('MPL-2.0',        r'Mozilla Public License'),
    ('EUPL',           r'European Union Public Licence|\bEUPL\b'),
    ('CC-BY-NC',       r'Attribution-NonCommercial'),
    ('CC-BY-SA',       r'Attribution-ShareAlike'),
    ('CC0-1.0',        r'CC0 1\.0|Creative Commons Zero'),
    ('CC-BY',          r'Creative Commons Attribution|Creative Commons Legal Code'),
    ('n8n-SUL',        r'Sustainable Use License|sustainable use'),
    ('USGov-PD',       r'not subject to copyright in the United States'),
    ('W3C',            r'W3C (Software|Document)|w3\.org/Consortium/Legal'),
    ('ACUERDO-CLICK',  r'you agree to the terms|must agree to the following terms'),
    ('POR-FICHERO',    r'All files with exception|with exception of those listed below'),
    ('DOS-LICENCIAS',  r'usa due licenze|due licenze|## Licenses|# Licenses'),
    ('AVISO-COPYRIGHT', r'^\s*(\xef\xbb\xbf)?Copyright\b'),
]

def clasifica(t):
    for nom, pat in REGLAS:
        m = re.search(pat, t, re.I | re.M)
        if m:
            return nom, m.group(0)[:70].replace('\n', ' ')
    return 'UNKNOWN', ''

cnt = collections.Counter()
filas = []
for fn in sorted(os.listdir(DIR)):
    if not fn.endswith('.txt'):
        continue
    slug = fn[:-4].replace('__', '/')
    t = open(os.path.join(DIR, fn), encoding='utf-8', errors='replace').read()
    fam, ev = clasifica(t)
    cnt[fam] += 1
    filas.append((slug, len(t.encode('utf-8')), fam, ev))

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'reclasifica181.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('slug\tbytes\tfamilia_2a_vuelta\tevidencia\n')
    for r in filas:
        fh.write('\t'.join(map(str, r)) + '\n')

print('== 2.a VUELTA sobre los 36 UNKNOWN ==')
for k, v in cnt.most_common():
    print('  %-16s %3d' % (k, v))
print('\n  resueltos = %d de 36   siguen UNKNOWN = %d' % (36 - cnt['UNKNOWN'], cnt['UNKNOWN']))
print('\n-- detalle --')
for s, b, f, e in filas:
    print('  %-46s %7d B  %-16s %s' % (s, b, f, e))
