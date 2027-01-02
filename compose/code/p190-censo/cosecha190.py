#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 190 -- 190-P1. Cosecha (slug -> familia declarada EN LA FILA) de los 8
ficheros de contenido, para auditar EL CENSO y no las celdas (nominacion 1 de la 190).

Patron del censo: una FILA de tabla markdown que cita `github.com/owner/repo` y
que lleva un token de familia de licencia. La familia se toma de la MISMA fila,
porque es lo que un compilador haria.

189-D6 / Patron 480: los tokens se casan con FRONTERA DE PALABRA. Sin ella,
`MIT` casa `committed`, `transmitted`, `unlimited`, `proximity`.
184-D6: las clases casi-universales se tachan -- aqui no se tacha ninguna porque
la familia es justamente lo que se audita, pero se publica el reparto.
"""
import os, re, sys, collections

RAIZ = sys.argv[1] if len(sys.argv) > 1 else '/home/user/travel-kb'
FICHEROS = ['agents/top.md', 'agents/trending.md', 'repos/foundations.md',
            'repos/trending.md', 'verticals/solutions.md', 'intel/market.md',
            'intel/trends.md', 'compose/patterns.md']

SLUG = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*?)(?=[)\s`,.;:\]"\']|/|$)')

# vocabulario CERRADO de familias. El orden importa: las mas especificas primero,
# porque `GPL-3.0` es subcadena de `AGPL-3.0` y `LGPL-3.0`.
FAMILIAS = [
    'AGPL-3.0', 'LGPL-3.0', 'LGPL-2.1', 'GPL-3.0', 'GPL-2.0',
    'Apache-2.0', 'BSD-3-Clause', 'BSD-2-Clause', 'MPL-2.0', 'EPL-2.0',
    'OSL-3.0', 'AFL-3.0', 'EUPL-1.2', 'CC0-1.0', 'CC-BY-4.0', 'CC-BY',
    'BUSL-1.1', 'Unlicense', 'ISC', 'MIT',
]
# frontera de palabra a ambos lados (189-D6). Los puntos y guiones se escapan.
RE_FAM = [(f, re.compile(r'(?<![A-Za-z0-9])' + re.escape(f) + r'(?![A-Za-z0-9])', re.I))
          for f in FAMILIAS]

def filas():
    for rel in FICHEROS:
        ruta = os.path.join(RAIZ, rel)
        if not os.path.exists(ruta):
            print('FALTA %s' % ruta, file=sys.stderr); continue
        with open(ruta, encoding='utf-8', errors='replace') as fh:
            for i, l in enumerate(fh, 1):
                if l.lstrip().startswith('|'):
                    yield rel, i, l

def main():
    out = []
    for rel, i, l in filas():
        slugs = set()
        for m in SLUG.finditer(l):
            owner, repo = m.group(1), m.group(2)
            if repo.lower().endswith('.git'): repo = repo[:-4]
            slugs.add('%s/%s' % (owner, repo))
        if not slugs: continue
        fams = [f for f, rx in RE_FAM if rx.search(l)]
        if not fams: continue
        # la familia cosechada es la PRIMERA del vocabulario ordenado que aparece
        for s in sorted(slugs):
            out.append((rel, i, s, fams[0], '|'.join(fams)))
    print('fichero\tlinea\tslug\tfamilia_cosechada\ttodas_las_familias_de_la_fila')
    for r in out:
        print('\t'.join(str(x) for x in r))
    # reparto al stderr, para no ensuciar el TSV
    c = collections.Counter(r[3] for r in out)
    print('--- reparto por familia cosechada ---', file=sys.stderr)
    for f, n in c.most_common():
        print('%-14s %d' % (f, n), file=sys.stderr)
    print('filas con slug+familia: %d' % len(out), file=sys.stderr)
    print('slugs distintos (minuscula): %d' % len({r[2].lower() for r in out}), file=sys.stderr)

main()
