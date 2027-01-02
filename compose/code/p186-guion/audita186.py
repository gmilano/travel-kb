#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 186 -- 184-D3 APLICADO A 186-P2. La reparacion prescrita dio delta +0.
Un 0 con delta 0 es indistinguible de "el instrumento no ejercita la diferencia".

HIPOTESIS DE LA AUDITORIA: el arreglo prescrito por la NOMINACION 2 es INERTE,
porque el defecto esta en DOS sitios y la nominacion nombra uno:
  (1) LIMPIA = r'[`*_]'                     <- borra el `_`   (el que nombra)
  (2) TOK = '[A-Za-z0-9][A-Za-z0-9._-]*/...'  <- NO ADMITE `_` (el que no nombra)
Con (1) arreglado y (2) roto, TOK trunca el slug en el `_` en vez de concatenarlo:
sigue casando ALGO, el recuento no se mueve, y no se recobra nada.
"""
import re, os
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md","README.md"]
TOK_ROTO  = r'[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*'
TOK_ARREG = r'[A-Za-z0-9][A-Za-z0-9._\-]*/[A-Za-z0-9][A-Za-z0-9._\-]*'.replace('._\\-', '._\\-_')
TOK_ARREG = r'[A-Za-z0-9][A-Za-z0-9._\-_]*/[A-Za-z0-9][A-Za-z0-9._\-_]*'
VIEJA = re.compile(r'[`*_]'); NUEVA = re.compile(r'[`*]')

print('=== AUDITORIA DE 186-P2: EL ARREGLO PRESCRITO ES INERTE? ===')
print()
print('  --- PRUEBA DIRECTA sobre una cadena con slug que lleva `_` ---')
caso = 'ver `hove-io/transit_model` -> `MobilityData/transit_model` en el catalogo'
for nlimpia, limpia in (('ROTA   ', VIEJA), ('REPARADA', NUEVA)):
    for ntok, tok in (('TOK ROTO  ', TOK_ROTO), ('TOK ARREGLADO', TOK_ARREG)):
        hits = re.findall(tok, limpia.sub('', caso))
        print(f'    LIMPIA {nlimpia} + {ntok:14} -> {hits}')
print()
print('  --- `_` esta en el conjunto de TOK? ---')
print(f"    TOK_ROTO  admite '_' : {bool(re.fullmatch(TOK_ROTO, 'a/b_c'))}")
print(f"    TOK_ARREG admite '_' : {bool(re.fullmatch(TOK_ARREG, 'a/b_c'))}")
print()

def extrae(limpia, tok):
    PAR = re.compile(r'(' + tok + r')\s*(?:→|->)\s*(' + tok + r')')
    out = []
    for f in F:
        p = os.path.join(RAIZ, f)
        if not os.path.exists(p): continue
        for i, l in enumerate(open(p, encoding='utf-8'), 1):
            for m in PAR.finditer(limpia.sub('', l)):
                out.append((f, i, m.group(1), m.group(2)))
    return out

print('  --- LAS CUATRO COMBINACIONES SOBRE EL CORPUS ENTERO ---')
res = {}
for nl, limpia in (('LIMPIA rota', VIEJA), ('LIMPIA reparada', NUEVA)):
    for nt, tok in (('TOK roto', TOK_ROTO), ('TOK arreglado', TOK_ARREG)):
        cr = extrae(limpia, tok)
        pares = {(a, b) for _, _, a, b in cr}
        con_ = sum(1 for _, _, a, b in cr if '_' in a or '_' in b)
        res[(nl, nt)] = (cr, pares)
        print(f'    {nl:16} + {nt:14} -> {len(cr):4} crudas, {len(pares):3} pares unicos, '
              f'{con_:3} filas con `_`')
print()
base = res[('LIMPIA rota', 'TOK roto')][1]
for k in res:
    if k == ('LIMPIA rota', 'TOK roto'): continue
    p = res[k][1]
    print(f'    vs base: {k[0]:16}+{k[1]:14}  aparecen {len(p-base):3}, desaparecen {len(base-p):3}')
print()
# El arreglo COMPLETO: LIMPIA reparada + TOK arreglado
cr_c, p_c = res[('LIMPIA reparada', 'TOK arreglado')]
hoy = set()
for f in F:
    p = os.path.join(RAIZ, f)
    if not os.path.exists(p): continue
    for l in open(p, encoding='utf-8'):
        for m in re.findall(TOK_ROTO, VIEJA.sub('', l)): hoy.add(m.lower())
rec = [(f, i, lado, s) for f, i, a, b in cr_c for lado, s in (('izq', a), ('der', b))
       if '_' in s and s.lower() not in hoy]
print(f'  === CON EL ARREGLO COMPLETO (LOS DOS SITIOS) ===')
print(f'    filas que recobran un slug con `_` inexistente hoy: {len(rec)}')
import collections
for s, n in collections.Counter(s for _, _, _, s in rec).most_common():
    ej = next(f'{f}:{i}' for f, i, _, ss in rec if ss == s)
    print(f'      {n:3}x  {s:50} (p.ej. {ej})')
D = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(D, 'recobradas186_completo.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('fichero\tlinea\tlado\tslug_recobrado\n')
    for f, i, lado, s in rec: fh.write(f'{f}\t{i}\t{lado}\t{s}\n')
