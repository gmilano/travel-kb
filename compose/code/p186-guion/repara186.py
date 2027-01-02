#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 186 -- 186-P2. El guion bajo borrado: reparar y RE-DERIVAR.

DEFECTO (hallado por la 185, Patron 464): los tres extractores de la 178 hacen
    LIMPIA = re.compile(r'[`*_]')
para quitar enfasis markdown, PERO su propio TOK declara `[A-Za-z0-9._-]`, que NO
incluye `_`. Resultado: TODO slug con guion bajo se registra MUTILADO, y 0 de 317
filas de `flechas_crudas178_defA.tsv` llevan `_`.

REPARACION: LIMPIA = r'[`*]'.

🔴 EL RIESGO DECLARADO EN EL SOBRE, Y SE MIDE: `_` TAMBIEN es enfasis markdown, asi
que la reparacion puede FABRICAR slugs donde habia `_texto_`. Se cuentan las dos cosas.
"""
import re, os, collections, json

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md","README.md"]
TOK = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*'
TOK_R = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*'   # identico: el bug esta en LIMPIA
PAR = re.compile(r'(' + TOK + r')\s*(?:→|->)\s*(' + TOK + r')')
VIEJA = re.compile(r'[`*_]')
NUEVA = re.compile(r'[`*]')

def extrae(limpia):
    out = []
    for f in F:
        p = os.path.join(RAIZ, f)
        if not os.path.exists(p): continue
        for i, l in enumerate(open(p, encoding='utf-8'), 1):
            for m in PAR.finditer(limpia.sub('', l)):
                out.append((f, i, m.group(1), m.group(2)))
    return out

viejas = extrae(VIEJA)
nuevas = extrae(NUEVA)

print('=== 186-P2 -- REPARACION DEL GUION BAJO ===')
print(f'  flechas crudas, LIMPIA ROTA     : {len(viejas)}')
print(f'  flechas crudas, LIMPIA REPARADA : {len(nuevas)}   (delta {len(nuevas)-len(viejas):+d})')
print()

# --- corpus de slugs "existentes hoy", extraido con la LIMPIA ROTA (como hace la KB) ---
hoy = set()
for f in F:
    p = os.path.join(RAIZ, f)
    if not os.path.exists(p): continue
    for l in open(p, encoding='utf-8'):
        for m in re.findall(TOK, VIEJA.sub('', l)):
            hoy.add(m.lower())
print(f'  slugs distintos en el corpus con la LIMPIA ROTA: {len(hoy)}')
print()

# --- METRICA SELLADA: filas de la re-extraccion cuyo izq o der lleva `_` y NO existe hoy ---
recobradas = []
for f, i, a, b in nuevas:
    for lado, s in (('izq', a), ('der', b)):
        if '_' in s and s.lower() not in hoy:
            recobradas.append((f, i, lado, s))
slugs_rec = sorted({s for _, _, _, s in recobradas})
print(f'  FILAS que recobran un slug con `_` inexistente hoy : {len(recobradas)}')
print(f'  SLUGS DISTINTOS recobrados                         : {len(slugs_rec)}')
print()

# --- el riesgo (b): la reparacion FABRICA slugs donde `_texto_` era enfasis? ---
# Un slug fabricado se reconoce porque el `_` esta en el BORDE del token (enfasis
# abriendo o cerrando), no en medio de una palabra.
borde = [s for s in slugs_rec if s.startswith('_') or s.endswith('_')
         or '/_' in s or '_/' in s]
print(f'  🔴 candidatos a slug FABRICADO por enfasis (`_` en borde): {len(borde)}')
for s in borde[:10]: print(f'      {s}')
print()

print('  --- los slugs recobrados, uno por uno ---')
cnt = collections.Counter(s for _, _, _, s in recobradas)
for s, n in cnt.most_common():
    ej = next((f'{f}:{i}' for f, i, _, ss in recobradas if ss == s), '')
    print(f'    {n:3}x  {s:52} (p.ej. {ej})')
print()

# --- pares unicos: cuantas filas cambian ---
pv = sorted({(a, b) for _, _, a, b in viejas})
pn = sorted({(a, b) for _, _, a, b in nuevas})
sv, sn = set(pv), set(pn)
print(f'  pares unicos, LIMPIA ROTA     : {len(pv)}')
print(f'  pares unicos, LIMPIA REPARADA : {len(pn)}')
print(f'  pares que DESAPARECEN : {len(sv-sn)}')
print(f'  pares que APARECEN    : {len(sn-sv)}')
print(f'  FILAS DE pares_unicos178.tsv QUE CAMBIAN: {len(sv^sn)} de {len(sv|sn)}')
print()
for a, b in sorted(sn-sv)[:12]: print(f'      + {a} -> {b}')
for a, b in sorted(sv-sn)[:12]: print(f'      - {a} -> {b}')

D = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(D, 'flechas186.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('fichero\tlinea\tizq\tder\n')
    for f, i, a, b in nuevas: fh.write(f'{f}\t{i}\t{a}\t{b}\n')
with open(os.path.join(D, 'recobradas186.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('fichero\tlinea\tlado\tslug_recobrado\n')
    for f, i, lado, s in recobradas: fh.write(f'{f}\t{i}\t{lado}\t{s}\n')
with open(os.path.join(D, 'pares_unicos186.tsv'), 'w', encoding='utf-8') as fh:
    for a, b in pn: fh.write(f'{a}\t{b}\n')

COTA = 10
print(f'  COTA SELLADA: >= {COTA} filas recobran un slug con `_` inexistente hoy')
print(f'    medido: {len(recobradas)} filas / {len(slugs_rec)} slugs distintos')
print(f'    filas de pares_unicos178.tsv que cambian: {len(sv^sn)} (publicado, lo pedia la cota)')
print(f'    VEREDICTO: {"ACIERTO" if len(recobradas) >= COTA else "REFUTADA"}')
