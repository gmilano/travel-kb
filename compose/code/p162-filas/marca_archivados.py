import sys, collections
# Marca 🔴 ARCHIVADO DENTRO de la última celda de cada fila objetivo.
# No inserta ni borra líneas: el número de columnas de la tabla no cambia.
tgt = collections.defaultdict(dict)
for ln in open(sys.argv[1]):
    f, L, s = ln.rstrip('\n').split('\t'); tgt[f][int(L)] = s
MARCA = ' 🔴 **ARCHIVADO** (censo p161/p162, verificado 2026-12-31)'
for f, rows in tgt.items():
    lines = open(f, encoding='utf-8').read().split('\n')
    for L, s in rows.items():
        o = lines[L-1]
        if not o.startswith('|'):
            print(f'SALTADA (no es fila): {f}:{L}'); continue
        r = o.rstrip()
        if not r.endswith('|'):
            print(f'SALTADA (no acaba en |): {f}:{L}'); continue
        before = r.count('|')
        new = r[:-1].rstrip() + MARCA + ' |'
        if new.count('|') != before:
            print(f'SALTADA (cambiaría columnas): {f}:{L}'); continue
        lines[L-1] = new
    open(f, 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'{f}: {len(rows)} filas marcadas')
