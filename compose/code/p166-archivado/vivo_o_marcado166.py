#!/usr/bin/env python3
"""166-P2, la pregunta que la cota SELLADA no hace.

El sobre cerro `166-P2` como «>= 10 de los barridos son archived:true». Eso ya se cumplio
con el 53 % del barrido hecho, y NO MIDE NADA: esta KB ya marca como archivados a
`apache/ofbiz`, a los SDK de Amadeus y a `apache/incubator-kie-optaplanner` (con su
descendiente vivo `TimefoldAI/timefold-solver` al lado). Es el fallo que `retail` p89
compro: una cota cumplida al doble que no discrimina.

La pregunta util es la del TITULO de la cota: archivado Y PRESENTADO COMO VIVO.
Para cada slug archivado se miran TODAS sus citas en los ficheros de catalogo y se
pregunta si alguna lleva marca de muerte cerca (misma linea o la siguiente).
Sin marca en NINGUNA cita -> recomendacion muerta presentada como viva.
"""
import re, sys, collections
MARCA = re.compile(r"archivad|archived|\bmuert|\bparad[oa]\b|descontinuad|deprecat|"
                   r"sin mantenimiento|no adoptable|⛔|no existe|sustituid|descendiente|"
                   r"renombrad|MOVIDO|movido", re.I)
arch = set()
for l in open(sys.argv[1], encoding="utf-8"):
    f = l.rstrip("\n").split("\t")
    if len(f) >= 2 and f[1] == "true":
        arch.add(f[0].lower())
pob = {s.strip().lower() for s in open(sys.argv[2], encoding="utf-8") if s.strip()}
objetivo = arch & pob
ficheros = sys.argv[3:]
citas = collections.defaultdict(list)
for path in ficheros:
    lines = open(path, encoding="utf-8").readlines()
    for i, l in enumerate(lines):
        low = l.lower()
        for s in objetivo:
            if "github.com/" + s in low:
                ctx = l + (lines[i+1] if i+1 < len(lines) else "")
                citas[s].append((path, i+1, bool(MARCA.search(ctx))))
print(f"slugs archivados que estan en la poblacion de catalogo: {len(objetivo)}")
print(f"de esos, con al menos una cita localizada: {len(citas)}\n")
mudos, marcados = [], []
for s in sorted(objetivo):
    c = citas.get(s, [])
    (marcados if any(x[2] for x in c) else mudos).append((s, c))
print(f"== MARCADOS en alguna cita (la KB ya lo dice): {len(marcados)} ==")
for s, c in marcados: print(f"   {s}  ({len(c)} citas)")
print(f"\n== 🔴 ARCHIVADOS Y PRESENTADOS COMO VIVOS EN TODAS SUS CITAS: {len(mudos)} ==")
for s, c in mudos:
    print(f"   {s}  ({len(c)} citas)" + ("" if c else "   <- 0 citas localizadas: cita fuera de tabla"))
    for p, n, _ in c[:3]: print(f"      {p}:{n}")
