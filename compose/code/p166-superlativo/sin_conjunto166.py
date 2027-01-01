#!/usr/bin/env python3
"""166-P5 - superlativos SIN conjunto nombrado.

Acento LITERAL (`más`), nunca `m[aá]s`: `164-D2` devolvio 0 donde la verdad era 230.
Un superlativo CON su conjunto nombrado no es un defecto y no se toca:
«el repo de viaje mas grande de la pasada» nombra el conjunto. «lo mas maduro del
vertical» tambien («el vertical»). «lo mas maduro que existe» no.
"""
import re, sys
SUP = re.compile(r"\b(el|la|lo|los|las)\s+(más|mayor|mejor|peor|único|única|primero|primera)\b"
                 r"|\b(más|mayor|mejor|peor)\s+\w+\s+(del|de la|de los|de las|de)\b", re.I)
# marcador de conjunto DENTRO de los 70 caracteres siguientes
CONJ = re.compile(r"\b(de|del|de la|de los|de las|entre|en el|en la|en este|de este|de esta|"
                  r"que se|que esta|que hay|sobre)\b", re.I)
for path in sys.argv[1:]:
    lines = open(path, encoding="utf-8").readlines()
    tot = sin = 0
    out = []
    for n, l in enumerate(lines, 1):
        for m in SUP.finditer(l):
            tot += 1
            cola = l[m.end():m.end()+70]
            if not CONJ.search(cola):
                sin += 1
                out.append((n, l[max(0,m.start()-40):m.end()+70].replace("\n"," ")))
    print(f"\n==== {path}: {tot} superlativos, {sin} SIN conjunto nombrado ====")
    for n, frag in out[:40]:
        print(f"  :{n}  …{frag}…")
