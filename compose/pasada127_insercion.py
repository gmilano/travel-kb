#!/usr/bin/env python3 -I
# -*- coding: utf-8 -*-
"""pasada 127 (travel) -- insercion en los OCHO ficheros de contenido. CERO RED.

Convenciones MEDIDAS EN CODIGO esta pasada (no heredadas de retail):
  - CINCO ficheros APPEND AL EOF
  - los DOS trending.md PREPEND en la linea de la primera cabecera '## 2026-'
  - intel/market.md: un bloque tras CADA UNA de las cuatro cabeceras '### <Region>'
    MAS un bloque al EOF. NO hay '### Global'.
Cada ancla se VERIFICA antes de escribir. Si una no coincide, NO SE ESCRIBE NADA.
Se cuentan lineas antes/despues para probar CERO BORRADOS.
"""
import os, sys

R = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(R)
B = os.path.join(R, "pasada127_bloques")


def leer(p):
    return open(p, encoding="utf-8").read()


def bloque(n):
    return leer(os.path.join(B, n))


EOF_MAP = [
    ("agents/top.md",          "agents_top.md"),
    ("repos/foundations.md",   "repos_foundations.md"),
    ("verticals/solutions.md", "verticals_solutions.md"),
    ("compose/patterns.md",    "patterns.md"),
    ("intel/trends.md",        "trends.md"),
]
PREPEND_MAP = [
    ("agents/trending.md", "agents_trending.md", 17),
    ("repos/trending.md",  "repos_trending.md",  16),
]
REGIONES = [("North America", 562), ("EMEA", 4732), ("APAC", 9898), ("LATAM", 14546)]

antes, plan = {}, []

# ---- 1) verificar TODAS las anclas antes de tocar nada -----------------------
for rel, blo in EOF_MAP:
    p = os.path.join(KB, rel)
    assert os.path.exists(p), "falta %s" % rel
    assert os.path.exists(os.path.join(B, blo)), "falta bloque %s" % blo
    antes[rel] = len(leer(p).split("\n"))

for rel, blo, linea in PREPEND_MAP:
    p = os.path.join(KB, rel)
    ls = leer(p).split("\n")
    antes[rel] = len(ls)
    real = ls[linea - 1]
    if not real.startswith("## 2026-"):
        sys.exit("ANCLA MALA en %s linea %d: %r" % (rel, linea, real[:60]))
    print("ok ancla  %-22s linea %5d -> %s" % (rel, linea, real[:54]))

mp = os.path.join(KB, "intel/market.md")
mls = leer(mp).split("\n")
antes["intel/market.md"] = len(mls)
for nombre, linea in REGIONES:
    real = mls[linea - 1].strip()
    if real != "### %s" % nombre:
        sys.exit("ANCLA MALA en market.md linea %d: %r (esperaba '### %s')"
                 % (linea, real[:60], nombre))
    print("ok region %-22s linea %5d -> %s" % (nombre, linea, real))
for texto, linea in (("## Opportunities by region", 560),
                     ("## Posicionamiento Globant", 19695)):
    if mls[linea - 1].strip() != texto:
        sys.exit("ANCLA MALA en market.md linea %d: %r" % (linea, mls[linea - 1][:60]))
    print("ok hito   %-22s linea %5d" % (texto[:22], linea))

# travel NO tiene '### Global' en market.md -- se verifica que sigue sin tenerlo
if any(l.strip() == "### Global" for l in mls):
    sys.exit("🔴 aparecio '### Global' en market.md: travel no lo tiene")
print("ok        sin '### Global' en market.md (convencion de travel)")

# ---- 2) escribir ------------------------------------------------------------
for rel, blo in EOF_MAP:
    with open(os.path.join(KB, rel), "a", encoding="utf-8") as fh:
        fh.write(bloque(blo))
    plan.append(rel)

for rel, blo, linea in PREPEND_MAP:
    p = os.path.join(KB, rel)
    ls = leer(p).split("\n")
    nuevo = ls[:linea - 1] + bloque(blo).rstrip("\n").split("\n") + [""] + ls[linea - 1:]
    open(p, "w", encoding="utf-8").write("\n".join(nuevo))
    plan.append(rel)

# market.md: de ABAJO ARRIBA para que los numeros de linea no se desplacen
mls = leer(mp).split("\n")
mls = mls + bloque("market_eof.md").rstrip("\n").split("\n")
for nombre, linea in sorted(REGIONES, key=lambda x: -x[1]):
    fn = "market_%s.md" % nombre.replace(" ", "_")
    mls = mls[:linea] + bloque(fn).rstrip("\n").split("\n") + mls[linea:]
open(mp, "w", encoding="utf-8").write("\n".join(mls))
plan.append("intel/market.md")

# ---- 3) probar CERO BORRADOS ------------------------------------------------
print()
print("%-24s %8s %8s %8s" % ("fichero", "antes", "despues", "delta"))
ok = True
total = 0
for rel in sorted(antes):
    d = len(leer(os.path.join(KB, rel)).split("\n"))
    total += d - antes[rel]
    print("%-24s %8d %8d %+8d" % (rel, antes[rel], d, d - antes[rel]))
    if d < antes[rel]:
        ok = False
print()
print("total de lineas anadidas: %+d" % total)
print("CERO BORRADOS:", "SI" if ok else "NO -- 🔴 REVISAR")
