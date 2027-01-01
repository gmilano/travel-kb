#!/usr/bin/env python3
"""166-P5 v2 - corregido tras el defecto 166-D2.

v1 exigia un marcador de conjunto DESPUES del final de su propio match, pero su segunda
alternativa (`mas \\w+ del`) YA CONSUMIA ese marcador. Resultado: «el acceso ... mas usado
DEL ECOSISTEMA open source» se marcaba como «sin conjunto nombrado», que es exactamente lo
contrario de la verdad. 435 de 435 falsos positivos en la cola larga.
Misma familia que `89-D5` (un instrumento que implementa la mitad de su propia regla):
la expresion se comio la evidencia que luego fue a buscar.

v2: un superlativo con marcador de conjunto pegado NO se busca siquiera; solo se mira
`el/la/lo + superlativo` y se exige el marcador en la ventana SIGUIENTE, sin consumirlo.
Acento LITERAL (`más`), nunca `m[aá]s` (`164-D2`).
"""
import re, sys
SUP = re.compile(r"\b(el|la|lo|los|las)\s+(más|mayor|mejor|peor|único|única)\b", re.I)
CONJ = re.compile(r"\b(del|de\s+la|de\s+los|de\s+las|de\s+todo|de\s+este|de\s+esta|de\s+esa|"
                  r"entre|en\s+el|en\s+la|en\s+este|en\s+esta|de\s+cuant|que\s+)", re.I)
VENTANA = 85
total = 0
for path in sys.argv[1:]:
    lines = open(path, encoding="utf-8").readlines()
    tot = sin = 0; out = []
    for n, l in enumerate(lines, 1):
        for m in SUP.finditer(l):
            tot += 1
            if not CONJ.search(l[m.end():m.end()+VENTANA]):
                sin += 1; out.append((n, l[max(0,m.start()-45):m.end()+VENTANA].replace("\n"," ")))
    total += sin
    print(f"\n==== {path}: {tot} superlativos `el/la/lo + sup`, {sin} SIN conjunto nombrado ====")
    for n, frag in out:
        print(f"  :{n}  …{frag}…")
print(f"\nTOTAL sin conjunto en los ficheros mirados: {total}")
