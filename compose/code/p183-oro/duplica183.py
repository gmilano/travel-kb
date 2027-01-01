#!/usr/bin/env python3
"""183-P1 (extra no sellado): cuantos de los 422 `## Patron` publicados repiten la REGLA
de otro ya publicado. Similitud por solapamiento de tokens de CONTENIDO del titulo."""
import re, sys, unicodedata
from itertools import combinations
txt = open(sys.argv[1], encoding='utf-8').read()
pat = re.findall(r'^## Patr[oó]n (\d+) — (.+)$', txt, re.M)
VACIAS = set('''el la los las un una unos unas de del al a y o u en con por para que se lo es son no
ni si su sus este esta esto ese esa eso como mas más pero sino porque cuando donde cual cuales
quien sobre entre hasta desde sin tras ante bajo cabe contra hacia segun según tiene hay ser
esta están está estan era fue han ha he'''.split())
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return set(w for w in re.findall(r'[a-z0-9_]+', s) if w not in VACIAS and len(w) > 2)
items = [(int(n), t, norm(t)) for n, t in pat]
print(f"patrones leidos: {len(items)}")
pares = []
for (n1,t1,s1),(n2,t2,s2) in combinations(items, 2):
    if not s1 or not s2: continue
    j = len(s1 & s2) / len(s1 | s2)
    if j >= 0.40:
        pares.append((round(j,2), n1, t1, n2, t2))
pares.sort(reverse=True)
print(f"pares con solapamiento de titulo >= 0.40: {len(pares)}\n")
for j,n1,t1,n2,t2 in pares:
    print(f"J={j}  Patron {n1} <-> Patron {n2}")
    print(f"   {n1}: {t1[:112]}")
    print(f"   {n2}: {t2[:112]}\n")
