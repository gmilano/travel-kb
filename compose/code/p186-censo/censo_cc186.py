#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 184 -- 186-P4. Censo de CELDAS `CC-*` del CORPUS ENTERO.

Una CELDA no es un TOKEN. El vistazo previo del sobre (§ 5) conto 1.290 TOKENS con
`grep -ohE`, que incluye prosa. Aqui solo cuentan las celdas de tabla markdown:
una fila es `| a | b | c |` y una celda es cada campo entre barras, limpiado de
adornos (`` ` ``, `**`, nota al pie).

🔴 LECCION DE `89-P1` DE `retail`, APLICADA A ESTA MEDICION: una clase que es
CASI UNIVERSAL POR CONSTRUCCION no puede perder una apuesta de concentracion.
`ND ausente` y `SA ausente` lo son (la mayoria de las licencias CC realmente no
llevan ND ni SA), asi que se PUBLICAN pero se marcan como NO COMPARABLES con
`version ausente`, que si es un defecto del identificador.
"""
import os, re, sys, collections

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
# pasada 186 -- 186-P4: patron ENSANCHADO. La 184 exigia `CC-` o `CC`; no casaba
# `CC BY` (con ESPACIO, 2 celdas medidas por 185-P3) ni separadores con espacio.
# Se admite espacio como separador en los dos puntos. Las minusculas ya iban por re.I.
CC_RE = re.compile(r'^CC[-_ ]?(?:BY|0)(?:[-_ ][A-Za-z0-9.]+)*$', re.I)
VER_RE = re.compile(r'(?:^|-)(\d+\.\d+)(?:-[A-Za-z]+)?$')

def limpia(c):
    c = c.strip()
    c = re.sub(r'\*\*|__|`|<br>|\[\^[^\]]*\]', '', c)
    c = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', c)   # enlaces markdown -> texto
    c = c.strip().strip('.,;:')
    return c.strip()

celdas = []   # (fichero, linea, valor)
for dp, dn, fns in os.walk(RAIZ):
    if '.git' in dp.split(os.sep):
        continue
    for fn in fns:
        if not fn.endswith('.md'):
            continue
        ruta = os.path.join(dp, fn)
        rel = os.path.relpath(ruta, RAIZ)
        try:
            ls = open(ruta, encoding='utf-8', errors='replace').read().split('\n')
        except Exception:
            continue
        for i, l in enumerate(ls, 1):
            s = l.strip()
            if not (s.startswith('|') and s.count('|') >= 3):
                continue
            for campo in s.strip('|').split('|'):
                v = limpia(campo)
                if v and CC_RE.match(v):
                    celdas.append((rel, i, v))

tot = len(celdas)
formas = collections.Counter(v for _, _, v in celdas)

def tiene(v, e):  return re.search(r'(?:^|-)' + e + r'(?:-|$)', v, re.I) is not None
def tiene_ver(v): return VER_RE.search(v) is not None

sin_ver = [c for c in celdas if not tiene_ver(c[2])]
sin_sa  = [c for c in celdas if not tiene(c[2], 'SA')]
sin_nc  = [c for c in celdas if not tiene(c[2], 'NC')]
sin_nd  = [c for c in celdas if not tiene(c[2], 'ND')]

print('=== 186-P4 -- CENSO DE CELDAS CC DEL CORPUS ENTERO ===')
print(f'  ficheros .md recorridos bajo {os.path.basename(RAIZ)}/')
print(f'  CELDAS CC totales : {tot}')
print(f'  formas distintas  : {len(formas)}')
print()
print('  --- clase de ausencia (sobre las %d celdas CC) ---' % tot)
print(f'  version ausente : {len(sin_ver):5}  ({100*len(sin_ver)/tot:5.1f} %)   <-- DEFECTO del identificador')
print(f'  SA ausente      : {len(sin_sa):5}  ({100*len(sin_sa)/tot:5.1f} %)   [NO COMPARABLE: casi universal]')
print(f'  NC ausente      : {len(sin_nc):5}  ({100*len(sin_nc)/tot:5.1f} %)   [NO COMPARABLE: casi universal]')
print(f'  ND ausente      : {len(sin_nd):5}  ({100*len(sin_nd)/tot:5.1f} %)   [NO COMPARABLE: casi universal]')
print()
print('  --- la mayor de las CUATRO, tal cual se sello ---')
cl = {'version': len(sin_ver), 'SA': len(sin_sa), 'NC': len(sin_nc), 'ND': len(sin_nd)}
mayor = max(cl, key=cl.get)
print(f'  mayor = {mayor} ({cl[mayor]})')
print()
print('  --- PREDICCION QUE LA 183 SELLO PARA QUE LA 184 LA REFUTARA ---')
bync_sin_sa = [c for c in celdas if tiene(c[2], 'NC') and not tiene(c[2], 'SA')]
by_sin_ver  = [c for c in celdas if tiene(c[2], 'BY') and not tiene_ver(c[2])]
print(f'  celdas CC-*NC* SIN SA      : {len(bync_sin_sa)}')
print(f'  celdas CC-*BY* SIN version : {len(by_sin_ver)}')
print(f'  => la 183 predijo  NC-sin-SA > BY-sin-version  : ' +
      ('ACIERTO' if len(bync_sin_sa) > len(by_sin_ver) else 'REFUTADA'))
print()
print('  --- 12 formas mas frecuentes ---')
for v, n in formas.most_common(12):
    print(f'    {n:5}  {v}')
print()
print('  --- celdas CC sin version, por fichero (top 10) ---')
for f, n in collections.Counter(c[0] for c in sin_ver).most_common(10):
    print(f'    {n:5}  {f}')
with open('censo_cc186.tsv', 'w', encoding='utf-8') as fh:
    fh.write('fichero\tlinea\tvalor\tsin_version\n')
    for f, i, v in celdas:
        fh.write(f'{f}\t{i}\t{v}\t{"SI" if not tiene_ver(v) else "NO"}\n')
print(f'\n  escrito censo_cc186.tsv ({tot} filas)')
