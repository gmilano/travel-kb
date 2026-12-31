#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasada 145 — `145-P1` (obligacion), `145-P2` y `145-P3`. CERO RED.

`145-P1` se puntua corriendo `pertenencia144.py` VERBATIM; aqui se cumple su OBLIGACION
sellada: donde esta publicado cada miembro del par y cual queda canonico.
`145-P2` anade `de patente` / `de marca` a la frontera derecha de `AUS` y re-cuenta.
`145-P3` cuenta las lineas publicadas que citan 238 o 300 como denominador de ausencias.

R1/R2/R3, SLUG y NO_REPO se copian LITERAL de pertenencia144.py (144-P1).
"""
import re, sys, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
OCHO = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
        "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]

# ---- copiado LITERAL de pertenencia144.py ----
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs", "topics", "search", "features", "apps", "settings", "about",
           "pricing", "collections", "sponsors", "login", "marketplace"}
AUS_143 = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b(?!\s+comercial)|'
                     r'Sin licencia\b(?!\s+comercial)|NO USAR|no le[ií]do|404 en las|'
                     r'0 de \d+ graf|FICHERO SIN CONCESI[OÓ]N', re.I)

# ---- `145-P2`: la MISMA regex con las dos clausulas de alcance de `144-D1` anadidas ----
ALC = r'(?!\s+(?:comercial|de\s+patente|de\s+marca))'
AUS_145 = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b' + ALC + r'|'
                     r'Sin licencia\b' + ALC + r'|NO USAR|no le[ií]do|404 en las|'
                     r'0 de \d+ graf|FICHERO SIN CONCESI[OÓ]N', re.I)

def slugs_de(linea):
    out = []
    for owner, repo in SLUG.findall(linea):
        if owner.lower() in NO_REPO:
            continue
        if repo.endswith(".git"):
            repo = repo[:-4]
        out.append(f"{owner}/{repo}")
    return list(dict.fromkeys(out))

def poblacion():
    """Las celdas que sobreviven R1^R2^R3 — la poblacion que sella `145-P2`."""
    out = []
    for f in DELIV:
        for i, linea in enumerate(open(f, encoding="utf-8"), 1):
            if not linea.lstrip().startswith("|"):          # R1
                continue
            ss = slugs_de(linea)
            if len(ss) != 1:                                # R2
                continue
            if not AUS_143.search(linea):                   # R3
                continue
            out.append({"f": f, "i": i, "slug": ss[0], "linea": linea.rstrip()})
    return out

# ============================ CONTROLES, ANTES DE TODO ============================
print("=== CONTROLES DE LA PASADA 145 (misma ruta de codigo que la medicion) ===")
ok = 0
lineas_por_fichero = {}
for f in OCHO:
    n = sum(1 for _ in open(f, encoding="utf-8"))
    lineas_por_fichero[f] = n
pos1 = all(v > 0 for v in lineas_por_fichero.values())
print(f"POS  los OCHO ficheros se abren y tienen lineas            = {pos1}   (esperado True)")
for f, n in lineas_por_fichero.items():
    print(f"        {f:26s} {n:7d} lineas")
ok += int(pos1)

pob = poblacion()
pos2 = len(pob) > 0
print(f"POS  la poblacion R1^R2^R3 no esta vacia: {len(pob):4d} celdas      = {pos2}   (esperado True)")
ok += int(pos2)

neg1 = len(slugs_de("| a [x](https://github.com/a/b) y [y](https://github.com/c/d) |")) == 2
print(f"NEG  una celda con DOS slugs se detecta como ambigua       = {neg1}   (esperado True)")
ok += int(neg1)

neg2 = not AUS_143.search("| x | **AGPL-3.0**, no sin licencia comercial |")
print(f"NEG  `sin licencia comercial` NO cuenta como ausencia      = {neg2}   (esperado True)")
ok += int(neg2)

# control POSITIVO y NEGATIVO de la regex NUEVA, por la misma ruta
neg3 = not AUS_145.search("| x | MIT, **sin licencia de patente** expresa |")
print(f"NEG  la regex NUEVA deja fuera `sin licencia de patente`   = {neg3}   (esperado True)")
ok += int(neg3)
pos3 = bool(AUS_145.search("| x | 🔴 **SIN LICENCIA** · no hay fichero |")) and \
       bool(AUS_143.search("| x | 🔴 **SIN LICENCIA** · no hay fichero |"))
print(f"POS  las DOS regex siguen viendo una ausencia de verdad    = {pos3}   (esperado True)")
ok += int(pos3)
print(f"CONTROLES: {ok}/6")
if not (pos1 and pos2 and pos3):
    print("🔴 UN CONTROL POSITIVO NO PASA — no se publica numero (144-D2 de retail 89)")
    sys.exit(1)
print()

# ============================ `145-P1` — OBLIGACION ============================
print("=== `145-P1` OBLIGACION: donde esta publicado cada miembro del par ===")
print("    (sellado: el re-run imprime 160 / 206 · ACIERTO solo ese par)")
PAR = re.compile(r'\b(238|300|160|161|200|205|206)\b')
CONTEXTO = re.compile(r'slug|celda|ausencia|denominador', re.I)
apariciones = collections.defaultdict(list)
for f in OCHO:
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        if not CONTEXTO.search(ln):
            continue
        for m in PAR.finditer(ln):
            a, b = max(0, m.start() - 40), min(len(ln), m.end() + 40)
            if CONTEXTO.search(ln[a:b]):
                apariciones[m.group(1)].append(f"{f}:{i}")
for k in ["238", "300", "160", "161", "200", "205", "206"]:
    refs = sorted(set(apariciones.get(k, [])))
    print(f"   {k:>4s} en contexto de ausencia: {len(refs):3d}  {', '.join(refs[:6])}")
print()

# ============================ `145-P3` ============================
print("=== `145-P3` MEDIDO: lineas que citan 238 o 300 como DENOMINADOR de ausencias ===")
print("    (sellado: 9 lineas · ACIERTO [4,18] · REFUTADA [0,3] y [19,inf))")
DEN = re.compile(r'\b(238|300)\b')
p3 = []
for f in OCHO:
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        for m in DEN.finditer(ln):
            a, b = max(0, m.start() - 40), min(len(ln), m.end() + 40)
            if re.search(r'slug|celda|ausencia|/', ln[a:b]) and CONTEXTO.search(ln):
                p3.append({"ref": f"{f}:{i}", "n": m.group(1), "txt": ln.strip()[:200]})
                break
print(f"   lineas            : {len(p3)}   <-- LA COTA")
for r in p3:
    print(f"      {r['ref']:28s} [{r['n']}]  {r['txt'][:140]}")
print()

# ============================ `145-P2` ============================
print("=== `145-P2` MEDIDO: celdas que caen al anadir `de patente` / `de marca` ===")
print("    (sellado: 2 celdas · ACIERTO [0,5] · REFUTADA [6,N])")
caen = [c for c in pob if not AUS_145.search(c["linea"])]
print(f"   poblacion N (R1^R2^R3)         : {len(pob)}")
print(f"   caen con la frontera ampliada  : {len(caen)}   <-- LA COTA")
for c in caen:
    print(f"      {c['f']}:{c['i']}  {c['slug']}")
    print(f"         {c['linea'].strip()[:190]}")
if not caen:
    print("   (cero: la figura `sin licencia de patente/marca` NO existe en este corpus.")
    print("    Se publica como resultado, no como silencio.)")
print()

# cuantas celdas del corpus ENTERO usan la figura, aunque no esten en la poblacion
FIG = re.compile(r'sin\s+licencia\s+de\s+(patente|marca)', re.I)
fig = []
for f in OCHO:
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        if FIG.search(ln):
            fig.append(f"{f}:{i}")
print(f"=== la figura `sin licencia de patente|marca` en los OCHO ficheros: {len(fig)} lineas ===")
for r in fig[:12]:
    print(f"   {r}")

json.dump({"controles": f"{ok}/6",
           "lineas_por_fichero": lineas_por_fichero,
           "poblacion_R1R2R3": len(pob),
           "cota_145_P2": len(caen),
           "caen_145_P2": [f"{c['f']}:{c['i']}" for c in caen],
           "cota_145_P3": len(p3),
           "lineas_145_P3": [r["ref"] for r in p3],
           "apariciones_par": {k: sorted(set(v)) for k, v in apariciones.items()},
           "figura_patente_marca": fig},
          open("compose/code/p145-denominador/denominador145.json", "w"),
          indent=1, ensure_ascii=False)
