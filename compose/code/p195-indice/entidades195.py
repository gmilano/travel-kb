#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`195-P1`, segunda mitad: indice de ENTIDADES -> fichero:linea sobre los 8 ficheros de
contenido.  Construido ENUMERANDO el texto, no la lista de candidatos de la 194.
Tres clases de entidad, porque son las tres que los candidatos de la 194 nombran:
  SLUG        owner/repo
  NORMA       una norma o jurisdiccion citada
  CIFRA       una cifra con unidad y fuente
192-D5: todo patron de slug lleva FRONTERA DERECHA.  CERO RED.
"""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

FICH = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
for f in FICH: assert os.path.isfile(f), f"RUTA INEXISTENTE: {f}"   # 184-D1

SLUG  = re.compile(r'(?<![A-Za-z0-9._/-])([A-Za-z0-9][A-Za-z0-9._-]{0,38})/([A-Za-z0-9][A-Za-z0-9._-]{0,38})(?![A-Za-z0-9._/-])')
NORMA = re.compile(r'(Reglamento\s+\(?UE\)?\s*20\d\d/\d+|Reglamento\s+20\d\d/\d+|AI Act|AIDA|'
                   r'C-?\d{1,4}/\d\d|ETIAS|\bEES\b|GDPR|RGPD|ODbL|LGPD|DSA\b|DMA\b)')
CIFRA = re.compile(r'\*\*([~<>]?\s?\d[\d.,]*\s?(?:%|M\s?USD|M\$|M€|mil millones|millones|'
                   r'USD|EUR|B USD)[^*]{0,40})\*\*')
# ruido: rutas, versiones y fechas tienen forma de slug
# `195-D5`: la v1 ponia `\d+` y usaba re.match, asi que descartaba TODO owner que EMPEZARA
# por digito -- `0xszilard/voyagio`, `0chu0/...`, `1sdv/...`, `1216-dev/...`.  El descarte era
# indistinguible de "ese nombre no se cita NUNCA", y asi se publico en la tabla de deriva.
# Arreglo: rechazar solo el owner ENTERAMENTE numerico (`0/100`, `2024/1689` ya los coge NORMA).
# Monotonia (194-D4): estrechar el filtro de ruido solo puede AÑADIR entradas, nunca quitarlas.
NOSLUG = re.compile(r'^(https?|www|\d+|[A-Za-z])$', re.I)

ent = collections.defaultdict(list)
for f in FICH:
    for i, ln in enumerate(open(f, encoding='utf-8', errors='replace'), 1):
        for m in SLUG.finditer(ln):
            o, r = m.group(1), m.group(2)
            if NOSLUG.match(o) or '.' in o and '/' not in o and o.count('.') > 1: continue
            if o.lower() in ('compose','agents','repos','intel','verticals','code','a','b','n'): continue
            ent[('SLUG', f"{o}/{r}".lower())].append(f"{f}:{i}")
        for m in NORMA.finditer(ln):
            ent[('NORMA', m.group(1).lower())].append(f"{f}:{i}")
        for m in CIFRA.finditer(ln):
            ent[('CIFRA', ' '.join(m.group(1).split()).lower())].append(f"{f}:{i}")

por = collections.Counter(k[0] for k in ent)
print("entidades indexadas por clase:")
for k, v in por.most_common(): print(f"  {k:6s} {v:6d}")
with open('compose/code/p195-indice/entidades195.tsv','w') as o:
    o.write("clase\tentidad\tapariciones\tprimer_locus\tultimo_locus\n")
    for (c, e), locs in sorted(ent.items()):
        o.write(f"{c}\t{e}\t{len(locs)}\t{locs[0]}\t{locs[-1]}\n")
print(f"\nescrito compose/code/p195-indice/entidades195.tsv  ({len(ent)} entradas)")

# 184-D1: comprobar que 3 loci al azar (deterministas) existen de verdad
import itertools
for (c, e), locs in itertools.islice(sorted(ent.items()), 0, 3):
    f, n = locs[0].rsplit(':', 1)
    assert len(open(f, encoding='utf-8', errors='replace').read().splitlines()) >= int(n), f"LINEA INEXISTENTE {locs[0]}"
print("control 184-D1: los 3 primeros loci existen ✅")
