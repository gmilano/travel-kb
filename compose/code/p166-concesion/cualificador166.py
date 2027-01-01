#!/usr/bin/env python3
"""166-P4, medida secundaria: contradiccion de CUALIFICADOR, no de familia.

Tras 166-D1 y 166-D2 la medida de familia da 0. La contradiccion que la nominacion 4 de la
165 senalo (`LetsFG`: «MIT puro» vs «MIT + addendum comercial`) NO es de familia: las dos
celdas dicen MIT. Es de CUALIFICADOR. Esto la mide aparte.
"""
import re, sys, collections
LICHDR = re.compile(r"licenc|licens", re.I)
SEP = re.compile(r"^\|[\s:|-]+\|?\s*$")
SLUG = re.compile(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?=[)\s|,.]|$)")
RESTR = re.compile(r"addendum|adenda|comercial|commercial|enterprise|dual|code only|scoped|alcance|restring|propietari|no operativ|1 ?%", re.I)
PURO  = re.compile(r"\bpur[ao]\b|\blimpi[ao]\b|\bíntegra\b|\bintegra\b|\breal\b|\bsin restricc", re.I)
def cells(l): return [c.strip() for c in l.strip().strip("|").split("|")]
obs = collections.defaultdict(list)
lines = open(sys.argv[1], encoding="utf-8").readlines()
licidx = None; i = 0
while i < len(lines):
    l = lines[i]
    if l.startswith("|") and i+1 < len(lines) and SEP.match(lines[i+1].rstrip()):
        h = cells(l); idxs = [k for k,x in enumerate(h) if LICHDR.search(re.sub(r"[*`]","",x))]
        licidx = idxs[0] if len(idxs) == 1 else None
        i += 2; continue
    if l.startswith("|") and licidx is not None:
        c = cells(l)
        if licidx < len(c):
            s = {m.group(1).lower().rstrip(".") for m in SLUG.finditer(l)}
            if len(s) == 1 and c[licidx]:
                cell = c[licidx]
                tag = ("RESTRINGIDA" if RESTR.search(cell) else
                       "PURA" if PURO.search(cell) else None)
                if tag: obs[next(iter(s))].append((tag, cell, i+1))
    i += 1
print("== slugs cuya columna de licencia afirma A LA VEZ «pura» y «restringida» ==")
n = 0
for slug, o in sorted(obs.items()):
    tags = {x[0] for x in o}
    if len(tags) >= 2:
        n += 1
        print(f"\n  {slug}")
        for t, cell, ln in o: print(f"    :{ln} [{t}] {cell[:105]}")
print(f"\nTOTAL: {n}")
