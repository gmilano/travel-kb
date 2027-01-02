#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 186 -- 186-P3. DETECTOR DE MODO GRAMATICAL del canal README.

`Patron 463` (pasada 185) se apoyaba en UN caso: `travel-bot`, cuyo README dice
«Suggested `LICENSE`: MIT». La pregunta: es un canal o una rareza?

Se clasifica CADA LINEA que MENCIONE una licencia, en:
  PROPOSITIVO  -- la menciona como algo que HABRIA que hacer (no es una concesion)
  DECLARATIVO  -- la menciona como algo que YA ES (es, o apunta a, una concesion)
  INDETERMINADO -- menciona licencia sin verbo que permita decidir (p.ej. una insignia suelta)

🔴 185-D1 APLICADO: `LICENSE` a secas NO es una mencion con modo -- es una etiqueta.
   Una insignia `![License](...)` tampoco lleva modo. Se cuentan APARTE, no como
   declarativas, porque meterlas con las declarativas inflaria el denominador del modo.
"""
import os, re, json, collections

D = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(D, 'readmes')

MENCION = re.compile(r'licen[sc]e|licen[sc]ing|licencia|\bMIT\b|Apache-?2|\bGPL\b|\bBSD\b|\bMPL\b|\bCC0\b|\bCC-BY', re.I)

PROPOSITIVO = [
    (r'\bsuggested\b', 'suggested'),
    (r'\brecommend(?:ed|s|ation)?\b', 'recommended'),
    (r'\bchoose a licen[sc]e\b', 'choose a license'),
    (r'\badd(?:ing)? a licen[sc]e\b', 'add a license'),
    (r'\bpick a licen[sc]e\b', 'pick a license'),
    (r'\bTODO\b', 'TODO'),
    (r'\bTBD\b', 'TBD'),
    (r'\bshould be licen[sc]ed\b', 'should be licensed'),
    (r'\bno licen[sc]e (?:yet|file|specified|provided)\b', 'no license yet'),
    (r'\bconsider(?:ing)? (?:the |a )?licen[sc]e', 'consider a license'),
    (r'\bplease (?:add|choose|select)\b', 'please add'),
    (r'\bwill be licen[sc]ed\b', 'will be licensed'),
]
DECLARATIVO = [
    (r'\blicen[sc]ed under\b', 'licensed under'),
    (r'\breleased under\b', 'released under'),
    (r'\bdistributed under\b', 'distributed under'),
    (r'\bavailable under\b', 'available under'),
    (r'\bis licen[sc]ed\b', 'is licensed'),
    (r'\bunder the .{0,24}licen[sc]e\b', 'under the X license'),
    (r'\bsee (?:the )?\[?LICEN[SC]E', 'see LICENSE'),
    (r'\bcopyright \(c\)', 'copyright (c)'),
    (r'\blicen[sc]e:\s*\**(?:MIT|Apache|GPL|BSD|MPL|CC0|CC-BY|AGPL|LGPL|ISC)', 'License: <SPDX>'),
    (r'\bthis (?:project|repo|repository|software|work) is licen[sc]ed\b', 'this project is licensed'),
]
INSIGNIA = re.compile(r'!\[[^\]]*licen[sc]e[^\]]*\]\(|img\.shields\.io/[^)]*licen[sc]e', re.I)

PRO = [(re.compile(p, re.I), n) for p, n in PROPOSITIVO]
DEC = [(re.compile(p, re.I), n) for p, n in DECLARATIVO]

filas = []
cont = collections.Counter()
marcas_pro = collections.Counter()
for fn in sorted(os.listdir(R)):
    ruta = os.path.join(R, fn)
    try:
        txt = open(ruta, encoding='utf-8', errors='replace').read()
    except Exception:
        continue
    slug = fn.replace('_', '/', 1)
    pro_hits, dec_hits, ins, menc = [], [], 0, 0
    for i, l in enumerate(txt.split('\n'), 1):
        if not MENCION.search(l):
            continue
        menc += 1
        if INSIGNIA.search(l):
            ins += 1
        for rx, n in PRO:
            if rx.search(l):
                pro_hits.append((i, n, l.strip()[:160])); break
        for rx, n in DEC:
            if rx.search(l):
                dec_hits.append((i, n)); break
    if menc == 0:
        clase = 'SIN_MENCION'
    elif pro_hits and not dec_hits:
        clase = 'PROPOSITIVO'
    elif pro_hits and dec_hits:
        clase = 'AMBOS'
    elif dec_hits:
        clase = 'DECLARATIVO'
    else:
        clase = 'INDETERMINADO'
    cont[clase] += 1
    for _, n, _t in pro_hits:
        marcas_pro[n] += 1
    filas.append((slug, clase, menc, len(pro_hits), len(dec_hits), ins, pro_hits))

tot = len(filas)
print('=== 186-P3 -- MODO GRAMATICAL DEL CANAL README ===')
print(f'  READMEs leidos: {tot}  (de 135 slugs muestreados; 6 no alcanzables)')
print()
for c in ('PROPOSITIVO', 'AMBOS', 'DECLARATIVO', 'INDETERMINADO', 'SIN_MENCION'):
    print(f'  {c:14} {cont[c]:4}  ({100*cont[c]/tot:5.1f} %)')
print()
pro = [f for f in filas if f[1] in ('PROPOSITIVO', 'AMBOS')]
print(f'  SLUGS DISTINTOS CON >=1 LINEA PROPOSITIVA: {len(pro)}')
print()
print('  --- uno por uno, con la linea textual ---')
for slug, clase, menc, np_, nd, ins, hits in pro:
    print(f'    {slug}   [{clase}]  menciones={menc} pro={np_} dec={nd}')
    for i, n, t in hits[:3]:
        print(f'        L{i}  <{n}>  {t}')
print()
print('  --- marcas propositivas que dispararon ---')
for n, k in marcas_pro.most_common():
    print(f'    {k:4}  {n}')

with open(os.path.join(D, 'modo186.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('slug\tclase\tmenciones\tlineas_pro\tlineas_dec\tinsignias\n')
    for slug, clase, menc, np_, nd, ins, _ in filas:
        fh.write(f'{slug}\t{clase}\t{menc}\t{np_}\t{nd}\t{ins}\n')
print(f'\n  escrito modo186.tsv ({tot} filas)')
