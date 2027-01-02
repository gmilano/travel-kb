#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 184 -- 184-P1. Re-escribir las celdas de licencia de los slugs del oro
en las TRES tablas, con el veredicto del brazo E, y clasificar cada cambio.

🔴 GUARDA CONTRA `89-D7` / `182-D*` (detectar la columna POR FORMA):
la columna de licencia se localiza por el ENCABEZADO de su propia tabla
(`Licencia` / `License`), NO por el aspecto del contenido de la celda.
Una fila sin tabla con encabezado reconocible NO se toca y se cuenta aparte.

Clasificacion del cambio, que es lo que `184-P1` apuesta:
  MEJORA       -> cambia la FAMILIA            (UNKNOWN -> CC-BY-3.0, CC-BY -> MPL-1.1)
  REFINAMIENTO -> misma familia y elementos, se anade VERSION  (CC-BY -> CC-BY-4.0)
  OTRO         -> misma familia, cambian ELEMENTOS (CC-BY-NC -> CC-BY-NC-SA-4.0)
"""
import os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brazos184 as B, metrica184 as M

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
TABLAS = ['agents/top.md', 'repos/foundations.md', 'verticals/solutions.md']
ENC_LIC = re.compile(r'licenc?ia|license', re.I)
SLUG_RE = re.compile(r'github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)')

def limpia(c):
    c = re.sub(r'\*\*|__|`|<br>|\[\^[^\]]*\]', '', c.strip())
    c = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c)
    return c.strip().strip('.,;:').strip()

oro = B.carga_oro(os.path.join('..', 'p182-entrada', 'adjudica182.tsv'),
                  os.path.join('..', 'p183-oro', 'oro183.tsv'))
corr = {}
for i, l in enumerate(open('oro184.tsv', encoding='utf-8')):
    if i: 
        f = l.rstrip('\n').split('\t'); corr[f[0]] = f[1]
oro.update(corr)

# veredicto del brazo E por slug
veredicto = {}
for s in oro:
    t = B.cuerpo(s)
    if t is not None:
        veredicto[s] = B.brazo_E(t)

cambios, iguales, sin_col, filas_tot = [], 0, [], 0
for rel in TABLAS:
    ruta = os.path.join(RAIZ, rel)
    ls = open(ruta, encoding='utf-8').read().split('\n')
    col = None            # indice de la columna de licencia de la tabla en curso
    for i, l in enumerate(ls):
        s = l.strip()
        if not (s.startswith('|') and s.count('|') >= 3):
            col = None
            continue
        campos = s.strip('|').split('|')
        # fila de encabezado: la siguiente linea es el separador ---
        nxt = ls[i+1].strip() if i+1 < len(ls) else ''
        if re.match(r'^\|[\s:|-]+\|$', nxt):
            col = next((k for k, c in enumerate(campos) if ENC_LIC.search(limpia(c))), None)
            continue
        m = SLUG_RE.search(s)
        if not m:
            continue
        slug = m.group(1).rstrip('.)')
        if slug not in veredicto:
            continue
        filas_tot += 1
        if col is None or col >= len(campos):
            sin_col.append((rel, i+1, slug)); continue
        pub = limpia(campos[col])
        nue = veredicto[slug]
        if pub == nue:
            iguales += 1
        else:
            if M.refina(nue, pub):
                clase = 'REFINAMIENTO'
            else:
                fp, ep, _ = M.parse(pub); fn_, en, _ = M.parse(nue)
                clase = 'OTRO' if (fp == fn_ and ep != en) else 'MEJORA'
            cambios.append((rel, i+1, slug, pub, nue, clase))

print('=== 184-P1 -- RE-ESCRITURA DE CELDAS CON EL BRAZO E ===')
print(f'  slugs del oro con veredicto   : {len(veredicto)}')
print(f'  filas de tabla localizadas    : {filas_tot}')
print(f'  filas sin columna de licencia : {len(sin_col)}  (NO se tocan)')
print(f'  celdas ya correctas           : {iguales}')
print(f'  CELDAS QUE CAMBIAN            : {len(cambios)}')
print()
cnt = collections.Counter(c[5] for c in cambios)
for k in ('REFINAMIENTO', 'MEJORA', 'OTRO'):
    print(f'    {k:13}: {cnt[k]}')
print()
print(f'  >>> 184-P1 predijo REFINAMIENTO > MEJORA : ' +
      ('ACIERTO' if cnt['REFINAMIENTO'] > cnt['MEJORA'] else 'REFUTADA'))
print()
print('  --- las celdas que cambian ---')
for rel, ln, slug, pub, nue, clase in cambios:
    print(f'    [{clase:12}] {rel}:{ln}  {slug}')
    print(f'                    {pub!r} -> {nue!r}')
with open('cambios184.tsv', 'w', encoding='utf-8') as fh:
    fh.write('fichero\tlinea\tslug\tpublicado\tbrazo_E\tclase\n')
    for r in cambios:
        fh.write('\t'.join(map(str, r)) + '\n')
if sin_col:
    print('\n  --- filas sin columna de licencia reconocible (auditoria) ---')
    for rel, ln, slug in sin_col[:15]:
        print(f'    {rel}:{ln}  {slug}')
