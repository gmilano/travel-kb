#!/usr/bin/env python3
"""166-G1 - la clase de columnas DELIBERADAMENTE FALSAS.

`agents/top.md:316` dice «MIT puro» y la nominacion 4 de la 165 lo llamo contradiccion.
No lo es: la cabecera de esa columna es «Lo que parece». La celda no es una afirmacion de
la KB, es la creencia que la KB esta CORRIGIENDO. Una pasada que «reconciliara» esa celda
destruiria un aviso correcto.

Esto enumera todas las tablas con una columna de ese tipo, en los ocho ficheros, para que
ninguna pasada futura las toque.
"""
import re, sys, glob
SEP = re.compile(r"^\|[\s:|-]+\|?\s*$")
PARECE = re.compile(r"lo que parece|parece ser|lo que aparenta|qué parece|what it looks|aparenta|"
                    r"creencia|mito|se decía|lo que se creía|antes decía|reclamado|afirmado por el badge", re.I)
def cells(l): return [c.strip() for c in l.strip().strip("|").split("|")]
tot_t = tot_r = 0
for path in sys.argv[1:]:
    lines = open(path, encoding="utf-8").readlines()
    i = 0
    while i < len(lines):
        if lines[i].startswith("|") and i+1 < len(lines) and SEP.match(lines[i+1].rstrip()):
            h = cells(lines[i])
            hits = [k for k,x in enumerate(h) if PARECE.search(re.sub(r"[*`]","",x))]
            if hits:
                j = i+2; n = 0
                while j < len(lines) and lines[j].startswith("|"):
                    n += 1; j += 1
                tot_t += 1; tot_r += n
                print(f"{path}:{i+1}  cols={h}  -> columna(s) deliberadamente falsa(s) {hits}, {n} filas")
                i = j; continue
        i += 1
print(f"\nTOTAL: {tot_t} tablas, {tot_r} filas cuya columna izquierda es FALSA POR DISENO.")
