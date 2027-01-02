#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P1: reconstruir el indice de entidades emitiendo un ANCLA DE TEXTO ademas del
numero de linea.  Mismos patrones que entidades195.py (COPIADOS LITERALES: la clase de
entidad no cambia, 192-D6 manda que el clasificador sea el mismo).  CERO RED."""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

FICH = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
for f in FICH: assert os.path.isfile(f), f"RUTA INEXISTENTE: {f}"   # 184-D1

# --- COPIADOS LITERALES de entidades195.py (192-D6: mismo clasificador) ---
SLUG  = re.compile(r'(?<![A-Za-z0-9._/-])([A-Za-z0-9][A-Za-z0-9._-]{0,38})/([A-Za-z0-9][A-Za-z0-9._-]{0,38})(?![A-Za-z0-9._/-])')
NORMA = re.compile(r'(Reglamento\s+\(?UE\)?\s*20\d\d/\d+|Reglamento\s+20\d\d/\d+|AI Act|AIDA|'
                   r'C-?\d{1,4}/\d\d|ETIAS|\bEES\b|GDPR|RGPD|ODbL|LGPD|DSA\b|DMA\b)')
CIFRA = re.compile(r'\*\*([~<>]?\s?\d[\d.,]*\s?(?:%|M\s?USD|M\$|M€|mil millones|millones|'
                   r'USD|EUR|B USD)[^*]{0,40})\*\*')
NOSLUG = re.compile(r'^(https?|www|\d+|[A-Za-z])$', re.I)
# --- fin de lo copiado ---

def ancla(ln):
    """Ancla de texto: la linea normalizada, recortada. Es lo que permite RE-ENCONTRAR
    la linea cuando el fichero PREPENDE y el numero caduca (Patron 518)."""
    s = re.sub(r'\s+', ' ', ln.strip())
    return s[:90]

ent = collections.defaultdict(list)
for f in FICH:
    for i, ln in enumerate(open(f, encoding='utf-8', errors='replace'), 1):
        a = ancla(ln)
        for m in SLUG.finditer(ln):
            o, r = m.group(1), m.group(2)
            if NOSLUG.match(o) or '.' in o and '/' not in o and o.count('.') > 1: continue
            if o.lower() in ('compose','agents','repos','intel','verticals','code','a','b','n'): continue
            ent[('SLUG', f"{o}/{r}".lower())].append((f"{f}:{i}", a))
        for m in NORMA.finditer(ln):
            ent[('NORMA', m.group(1).lower())].append((f"{f}:{i}", a))
        for m in CIFRA.finditer(ln):
            ent[('CIFRA', ' '.join(m.group(1).split()).lower())].append((f"{f}:{i}", a))

por = collections.Counter(k[0] for k in ent)
print("entidades indexadas por clase:")
for k, v in por.most_common(): print(f"  {k:6s} {v:6d}")
OUT = 'compose/code/p197-ancla/entidades197.tsv'
with open(OUT, 'w', encoding='utf-8') as o:
    o.write("clase\tentidad\tapariciones\tprimer_locus\tancla_primero\tultimo_locus\n")
    for (c, e), locs in sorted(ent.items()):
        o.write(f"{c}\t{e}\t{len(locs)}\t{locs[0][0]}\t{locs[0][1]}\t{locs[-1][0]}\n")
print(f"\nescrito {OUT}  ({len(ent)} entradas)")
print("FIN")
