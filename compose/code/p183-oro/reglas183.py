#!/usr/bin/env python3
"""183-P1: duplicacion VERBATIM de la REGLA entre patrones publicados.
Unidad: el parrafo que empieza por **Regla** dentro de cada `## Patron`."""
import re, sys, unicodedata, hashlib
from collections import defaultdict
txt = open(sys.argv[1], encoding='utf-8').read()
bloques = re.split(r'^## Patr[oó]n (\d+)', txt, flags=re.M)
pares = [(int(bloques[i]), bloques[i+1]) for i in range(1, len(bloques)-1, 2)]
print(f"bloques `## Patron`: {len(pares)}")
def limpia(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'[`*«»_]', '', s)
    return re.sub(r'\s+', ' ', s).strip()
reglas = {}
for n, body in pares:
    m = re.search(r'\*\*Regla[^*]*\*\*:?\s*(.+?)(?=\n\n|\Z)', body, re.S)
    if m:
        r = limpia(m.group(1))
        if len(r) > 60:
            reglas[n] = r
print(f"patrones con parrafo **Regla** de >60 car.: {len(reglas)}")
grupos = defaultdict(list)
for n, r in reglas.items():
    grupos[hashlib.sha1(r.encode()).hexdigest()].append(n)
dups = {k: sorted(v) for k, v in grupos.items() if len(v) > 1}
tot = sum(len(v) for v in dups.values())
print(f"\nREGLAS VERBATIM REPETIDAS: {len(dups)} textos distintos, {tot} patrones implicados")
for k, v in sorted(dups.items(), key=lambda x: -len(x[1])):
    print(f"\n  patrones {v}  ({len(v)} veces)")
    print(f"    «{reglas[v[0]][:190]}…»")
