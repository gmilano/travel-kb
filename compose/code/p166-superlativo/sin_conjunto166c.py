#!/usr/bin/env python3
"""166-P5 v3 - corregido tras el defecto 166-D3.

v2 seguia midiendo POR LINEA. Los ficheros de esta KB van con salto duro a ~95 columnas,
asi que TODO superlativo que cae cerca de la columna de corte pierde su conjunto al otro
lado del salto: `:494` «Tambien es la mas <FIN DE LINEA> permisiva del plano» se reportaba
como «sin conjunto». Ademas el marcador `de APAC-India` (`de` + nombre propio) no estaba
en el vocabulario, y `:201` nombra su conjunto perfectamente.

v3: se unen las lineas de cada parrafo antes de buscar, y el marcador de conjunto admite
`de` + cualquier cosa. Sigue midiendo con acento LITERAL (`164-D2`).
Las filas de tabla se miran una a una (no se unen): una tabla no es un parrafo.
"""
import re, sys
SUP = re.compile(r"\b(el|la|lo|los|las)\s+(más|mayor|mejor|peor|único|única)\b", re.I)
CONJ = re.compile(r"\b(de|del|entre|en)\s+\S", re.I)
VENTANA = 90

def parrafos(lines):
    """Devuelve (texto, linea_inicial). Une prosa envuelta; no une filas de tabla."""
    buf, start = [], None
    for n, l in enumerate(lines, 1):
        s = l.rstrip("\n")
        if s.startswith("|") or not s.strip() or s.startswith("#") or s.startswith("```"):
            if buf: yield " ".join(buf), start; buf, start = [], None
            if s.startswith("|"): yield s, n
            continue
        if start is None: start = n
        buf.append(s.strip())
    if buf: yield " ".join(buf), start

total = 0
for path in sys.argv[1:]:
    lines = open(path, encoding="utf-8").readlines()
    tot = sin = 0; out = []
    for txt, n in parrafos(lines):
        for m in SUP.finditer(txt):
            tot += 1
            if not CONJ.search(txt[m.end():m.end()+VENTANA]):
                sin += 1; out.append((n, txt[max(0,m.start()-45):m.end()+VENTANA]))
    total += sin
    print(f"\n==== {path}: {tot} superlativos, {sin} SIN conjunto nombrado ====")
    for n, frag in out: print(f"  :{n}  …{frag}…")
print(f"\nTOTAL sin conjunto: {total}")
