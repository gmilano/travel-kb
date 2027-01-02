#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 185. Reparacion posicional de `censo_cc184.tsv`.

La 184 escribio el censo ANTES de ANTEPONER sus propias secciones. Desfase medido
contra `git diff -U0 17d3c12 0c4adef`: +40 lineas insertadas en la 17 de
`agents/trending.md` y +65 en la 16 de `repos/trending.md`.

Se emite `censo_cc185.tsv` con una columna `linea_185` verificada celda a celda: la
reparacion solo se escribe si el valor APARECE de verdad en la linea reparada.
"""
import csv, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
# 🔴 LA RECURSION, Y ES EL PROPIO AVISO DE `Receta P185-1`: esta pasada TAMBIEN antepone,
# asi que un desfase fijado a mano (+40 / +65, el de la 184) queda caduco en cuanto se
# escribe la seccion de la 185. La version que se publica NO fija el desfase: lo BUSCA y lo
# VERIFICA. Para cada fichero prueba desfases candidatos y se queda con el que valida TODAS
# sus celdas; si ninguno las valida todas, no inventa: lo deja en NO_RESUELTA.
# Medido tras la anteposicion de la 185: agents/trending.md +67 (40+27), repos/trending.md
# +125 (65+60). El instrumento los redescubre solo.
ANTEPONEN = {'agents/trending.md': 17, 'repos/trending.md': 16}
cache = {}
def L(f):
    if f not in cache:
        cache[f] = open(os.path.join(R, f), encoding='utf-8', errors='replace').read().split('\n')
    return cache[f]
def limpia(c):
    c = c.strip(); c = re.sub(r'\*\*|__|`|<br>|\[\^[^\]]*\]', '', c)
    c = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c); return c.strip().strip('.,;:').strip()
CC = re.compile(r'^CC-?(?:BY|0)(?:[-_][A-Za-z0-9.]+)*$', re.I)
def celdas(t):
    s = t.strip()
    if not (s.startswith('|') and s.count('|') >= 3): return []
    return [v for v in (limpia(c) for c in s.strip('|').split('|')) if v and CC.match(v)]

def descubre(f, pend):
    """Busca el desfase que valida TODAS las celdas pendientes de `f`. No lo fija a mano."""
    ls = L(f)
    for d in range(1, 4001):
        if all(0 < n + d <= len(ls) and v in celdas(ls[n + d - 1]) for n, v in pend):
            return d
    return None

filas = list(csv.DictReader(open(os.path.join(R, 'compose/code/p184-celdas/censo_cc184.tsv'),
                                 encoding='utf-8'), delimiter='\t'))
# fase 1: que celdas NO estan donde dicen, por fichero
pend = {}
for fila in filas:
    f, n, v = fila['fichero'], int(fila['linea']), fila['valor']
    if not os.path.exists(os.path.join(R, f)): continue
    ls = L(f)
    if not (0 < n <= len(ls) and v in celdas(ls[n-1])):
        pend.setdefault(f, []).append((n, v))
DESC = {}
print('=== DESFASE DESCUBIERTO (no fijado a mano) ===')
for f, ps in sorted(pend.items()):
    d = descubre(f, ps)
    DESC[f] = d
    print(f'  {f:24s} celdas descolocadas={len(ps):3d}  desfase que las valida TODAS: '
          f'{("+%d" % d) if d else "NINGUNO"}')
print()

sal, rep, ya, fallo = [], 0, 0, 0
for fila in filas:
    f, n, v = fila['fichero'], int(fila['linea']), fila['valor']
    ls = L(f) if os.path.exists(os.path.join(R, f)) else None
    if ls is None:
        sal.append((f, n, n, v, fila['sin_version'], 'FICHERO_AUSENTE')); continue
    if 0 < n <= len(ls) and v in celdas(ls[n-1]):
        ya += 1; sal.append((f, n, n, v, fila['sin_version'], 'YA_CORRECTA')); continue
    d = DESC.get(f)
    ins = ANTEPONEN.get(f)
    m = n + d if (d and ins is not None and n >= ins) else n
    if d and 0 < m <= len(ls) and v in celdas(ls[m-1]):
        rep += 1; sal.append((f, n, m, v, fila['sin_version'], f'REPARADA_POR_DESFASE_{d:+d}'))
    else:
        fallo += 1; sal.append((f, n, n, v, fila['sin_version'], 'NO_RESUELTA'))
print('=== REPARACION POSICIONAL DEL CENSO ===')
print(f'  ya correctas          : {ya}')
print(f'  reparadas por desfase : {rep}')
print(f'  NO resueltas          : {fallo}')
print(f'  total                 : {len(sal)}')
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'censo_cc185.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('fichero\tlinea_184\tlinea_185\tvalor\tsin_version\testado\n')
    for r in sal: fh.write('\t'.join(map(str, r)) + '\n')
print('  escrito censo_cc185.tsv')
