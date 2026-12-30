#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 127 -- `127-P2`: ¿cambia algo hacer `familia()` insensible a caja?
PRUEBA DE COMPORTAMIENTO, no lectura del codigo: se compara familia(txt) con
familia(txt.lower()) y familia(txt.upper()) sobre los cuerpos REALES.
Si familia() ya es insensible, los tres coinciden en TODOS.
"""
import os, sys, json, csv, subprocess
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R)
import lector_concesion_v3 as L
import re

cuerpos = {}
for d in ("pasada126_cuerpos", "pasada127_cuerpos"):
    p = os.path.join(R, d)
    if os.path.isdir(p):
        for n in sorted(os.listdir(p)):
            f = os.path.join(p, n)
            if os.path.isfile(f):
                cuerpos[n] = open(f, encoding="utf-8", errors="replace").read()

print("cuerpos locales disponibles: %d (CERO RED)\n" % len(cuerpos))
print("%-54s %-11s %-11s %-11s %s" % ("fichero", "normal", "lower()", "upper()", "coinciden"))
print("-" * 112)
difs = 0
for n, t in cuerpos.items():
    a = L.familia(t)[0]; b = L.familia(t.lower())[0]; c = L.familia(t.upper())[0]
    ok = (a == b == c)
    difs += 0 if ok else 1
    print("%-54s %-11s %-11s %-11s %s" % (n[:54], a, b, c, "si" if ok else "🔴 NO"))

print()
print("ficheros cuya familia CAMBIA al plegar la caja: %d de %d" % (difs, len(cuerpos)))
print("⇒ `familia()` %s insensible a caja" % ("YA ES" if difs == 0 else "NO es"))
print()
print("Y la frase de la nominacion 2, verificada en el codigo:")
src = open(os.path.join(R, "lector_concesion_v2.py"), encoding="utf-8").read()
print("  lector_concesion_v2.py  por_titulo usa re.I :", bool(re.search(r'def por_titulo.*?re\.I', src, re.S)))
print("  lector_concesion_v2.py  por_cuerpo usa re.I :", bool(re.search(r'def por_cuerpo.*?re\.I', src, re.S)))
json.dump({"cuerpos": len(cuerpos), "cambian_al_plegar_caja": difs},
          open(os.path.join(R, "pasada127_p2_caja.json"), "w"), indent=1)
