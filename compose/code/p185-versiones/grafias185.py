#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 185 -- 185-P3. Barrido de GRAFIAS ROTAS de identificadores CC en el corpus.

Una grafia rota es un identificador CC que NO case el patron canonico
  CC0-1.0 | CC-BY[-NC][-SA][-ND]-<ver>
pero que un lector humano reconoceria como CC. El filtro `CC-BY` no las casa
todas: `CCBY` no lleva separador.
"""
import os, re, collections
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
CANON = re.compile(r'^(?:CC0-1\.0|CC-BY(?:-NC)?(?:-SA|-ND)?-\d\.\d)$')
# cualquier cosa que EMPIECE por CC y huela a licencia CC
SOSPECHA = re.compile(r'\bCC[-_ ]?(?:BY|0|NC|SA|ND)[A-Za-z0-9.\-_]*', re.I)
def limpia(c):
    c = c.strip(); c = re.sub(r'\*\*|__|`|<br>|\[\^[^\]]*\]', '', c)
    c = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c)
    return c.strip().strip('.,;:').strip()
rotas = collections.Counter(); donde = collections.defaultdict(list)
for dp, dn, fns in os.walk(R):
    if '.git' in dp.split(os.sep): continue
    for fn in fns:
        if not fn.endswith('.md'): continue
        ruta = os.path.join(dp, fn); rel = os.path.relpath(ruta, R)
        try: ls = open(ruta, encoding='utf-8', errors='replace').read().split('\n')
        except Exception: continue
        for i, l in enumerate(ls, 1):
            s = l.strip()
            if not (s.startswith('|') and s.count('|') >= 3): continue
            for campo in s.strip('|').split('|'):
                v = limpia(campo)
                if not v: continue
                m = SOSPECHA.fullmatch(v)
                if m and not CANON.match(v):
                    rotas[v] += 1; donde[v].append(f'{rel}:{i}')
print('=== 185-P3 -- GRAFIAS CC ROTAS EN CELDAS DE TABLA ===\n')
print(f'  grafias rotas DISTINTAS: {len(rotas)}')
print(f'  celdas afectadas       : {sum(rotas.values())}\n')
for v, n in rotas.most_common():
    clase = ('SIN SEPARADOR' if re.match(r'^CC(?:BY|0)', v, re.I) and '-' not in v[:4]
             else 'SIN VERSION' if not re.search(r'\d\.\d', v) else 'OTRA')
    print(f'  {n:4d}  {v:18s} [{clase}]')
    for d in donde[v][:3]: print(f'          {d}')
print(f'\n  COTA 185-P3 (>= 3 grafias rotas DISTINTAS): '
      f'{"ACIERTO" if len(rotas) >= 3 else "REFUTADA"} ({len(rotas)})')
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grafias185.tsv'), 'w', encoding='utf-8') as fh:
    fh.write('grafia\tceldas\tubicaciones\n')
    for v, n in rotas.most_common(): fh.write(f'{v}\t{n}\t{";".join(donde[v])}\n')
