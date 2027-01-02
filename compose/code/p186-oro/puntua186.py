#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 186 -- 186-P1. Re-puntaje con el ORO CORREGIDO A MANO.

UNA SOLA VARIABLE CAMBIA: el ORO. El clasificador (`clasifica185f.py`), la metrica,
el selector de columna y `normaliza()` son los de la 185, SIN TOCAR -- el sobre lo
exige ("SIN tocar clasifica185f.py").

METRICA DECLARADA EN EL SOBRE: IGUALDAD EXACTA de brazo_F contra oro186.
Se declaro ademas POR QUE no esta jubilada: `Patron 456`/`465` jubilaron la igualdad
exacta para comparar E contra F con el ORO FIJO. Aqui lo que cambia ES el oro, y la
metrica jerarquica es insensible por construccion (daba 77 = 77).
"""
import os, sys, collections
D = os.path.dirname(os.path.abspath(__file__))
P184 = os.path.abspath(os.path.join(D, '..', 'p184-celdas'))
P185 = os.path.abspath(os.path.join(D, '..', 'p185-versiones'))
sys.path.insert(0, P184); sys.path.insert(0, P185)
import brazos184 as B
import clasifica185f as F

# --- cadena de oro, IDENTICA a la de puntua185.py ---
oro = B.carga_oro(os.path.join(P184, '..', 'p182-entrada', 'adjudica182.tsv'),
                  os.path.join(P184, '..', 'p183-oro', 'oro183.tsv'))
for i, l in enumerate(open(os.path.join(P184, 'oro184.tsv'), encoding='utf-8')):
    if i:
        f = l.rstrip('\n').split('\t'); oro[f[0]] = f[1]
oro185 = dict(oro)

# --- capa 186: la correccion a mano, leida del CUERPO ---
corr = {}
for i, l in enumerate(open(os.path.join(D, 'oro186.tsv'), encoding='utf-8')):
    if i:
        f = l.rstrip('\n').split('\t')
        if len(f) >= 2 and f[0]: corr[f[0]] = f[1]
oro186 = dict(oro185); oro186.update(corr)

cuerpos = {s: B.cuerpo(s) for s in oro186}
vivos = {s: t for s, t in cuerpos.items() if t is not None}

print('=== 186-P1 -- RE-PUNTAJE CON EL ORO CORREGIDO A MANO ===')
print(f'  cuerpos del oro legibles: {len(vivos)}')
print(f'  celdas corregidas a mano: {len(corr)}  (de {len(oro186)} en el oro)')
print()
# 185-D1: las 8 corregidas, estan TODAS entre los cuerpos legibles?
faltan = [s for s in corr if s not in vivos]
print(f'  🔴 control: corregidas SIN cuerpo legible: {len(faltan)} {faltan if faltan else ""}')
print()

def exactos(oro_d, brazo):
    return sum(1 for s, t in vivos.items() if brazo(t) == oro_d[s])

fila = []
for nombre, oro_d in (('oro185 (el vigente)', oro185), ('oro186 (corregido)', oro186)):
    e = exactos(oro_d, B.brazo_E); f = exactos(oro_d, (lambda t: F.clasifica(t)[0]))
    fila.append((nombre, e, f))

print('  puntuador: IGUALDAD EXACTA')
print(f'  {"oro":24} {"brazo E":>8} {"brazo F":>8}')
for n, e, f in fila:
    print(f'  {n:24} {e:8} {f:8}')
print()
e185, f185 = fila[0][1], fila[0][2]
e186, f186 = fila[1][1], fila[1][2]
print(f'  brazo F: {f185} -> {f186}   (delta {f186-f185:+d})')
print(f'  brazo E: {e185} -> {e186}   (delta {e186-e185:+d})')
print()
print('  --- las 8 corregidas, celda a celda ---')
for s in corr:
    if s not in vivos: continue
    t = vivos[s]
    print(f'    {s:28} oro185={oro185[s]:14} oro186={oro186[s]:14} '
          f'E={B.brazo_E(t):14} F={(lambda t: F.clasifica(t)[0])(t):14}  F==oro186: {(lambda t: F.clasifica(t)[0])(t)==oro186[s]}')
print()
COTA = 70
print(f'  COTA SELLADA: >= 7 de 8 cuerpos con version legible Y brazo F >= {COTA} exactos')
print(f'    cuerpos con version legible (adjudicados a mano): {len(corr)} de 8')
print(f'    brazo F exactos contra oro186: {f186}')
print(f'    VEREDICTO: {"ACIERTO" if (len(corr) >= 7 and f186 >= COTA) else "REFUTADA"}')
