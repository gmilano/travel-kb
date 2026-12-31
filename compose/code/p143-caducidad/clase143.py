#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lo que `143-P2` DE VERDAD midio. CERO RED.
Un 200 sobre un slug que esta KB publica como «sin concesion» puede ser tres cosas distintas:
  A CADUCIDAD REAL  -- ninguna celda del slug nombra familia: la KB solo dice ausencia y el
                       fichero existe hoy. Es lo que la nominacion 1 pedia contar.
  B `Patron 294`    -- otra celda del MISMO slug YA publica la familia leida del fichero: la
                       ausencia se corrigio por APENDICE y la celda vieja sigue en pie.
  C ARTEFACTO       -- ninguna celda afirma ausencia de verdad; lo metio el vocabulario.
"""
import re, json, collections, sys
sys.path.insert(0, "compose/code/p143-caducidad")
import fam143 as F

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+)')
# vocabulario de AUSENCIA, con la leccion de `142-D4` aplicada a mi propio vocabulario:
# `sin licencia comercial` NO es una ausencia, es una RESTRICCION. Se exige frontera por la derecha.
AUS = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b(?!\s+comercial)|'
                 r'Sin licencia\b(?!\s+comercial)|NO USAR|no le[ií]do|404 en las|'
                 r'0 de \d+ graf|FICHERO SIN CONCESI[OÓ]N', re.I)
MALA = re.compile(r'sin licencia comercial', re.I)

hits = {}
for arch in ["compose/code/p143-caducidad/p2_hits.txt", "compose/code/p143-caducidad/p3_hits.txt"]:
    for ln in open(arch):
        p = ln.split()
        if len(p) >= 5:
            hits.setdefault(p[0], []).append(f"{p[2]}@{p[1]} ({p[4]} B)")

# familias por celda, con los CUATRO tokens no-familia ya retirados (la leccion de 143-P1)
celdas = F.celdas_con(F.V_4)

print("=== CONTROL DEL VOCABULARIO DE AUSENCIA (la leccion de `142-D4`, aplicada a MI regex) ===")
for t, esp in [("| x | **AGPL-3.0** | **No** sin licencia comercial |", False),
               ("| x | 🔴 **SIN LICENCIA** · no hay fichero |", True),
               ("| x | sin concesión |", True),
               ("| x | **NO** sin licencia comercial |", False)]:
    got = bool(AUS.search(t))
    print(f"   {'OK ' if got == esp else '🔴 '} esperado={esp} medido={got}   {t}")
print()

clase, detalle = {}, {}
for s in sorted(hits):
    cs = celdas.get(s, [])
    aus = [c for c in cs if AUS.search(c["fila"])]
    fams = set()
    for c in cs:
        fams |= set(c["fam"])
    if not aus:
        clase[s] = "C_ARTEFACTO"
    elif fams:
        clase[s] = "B_PATRON_294"
    else:
        clase[s] = "A_CADUCIDAD_REAL"
    detalle[s] = {"grafias": hits[s], "celdas": len(cs), "celdas_ausencia": len(aus),
                  "familias_ya_publicadas": sorted(fams),
                  "refs_ausencia": [c["ref"] for c in aus]}

cnt = collections.Counter(clase.values())
print(f"=== LOS {len(hits)} SLUGS CON FICHERO DE CONCESION HOY, CLASIFICADOS ===")
for k in ["A_CADUCIDAD_REAL", "B_PATRON_294", "C_ARTEFACTO"]:
    print(f"   {k:20s} {cnt.get(k,0)}")
print()
for k in ["A_CADUCIDAD_REAL", "B_PATRON_294", "C_ARTEFACTO"]:
    print(f"--- {k} ---")
    for s in sorted(hits):
        if clase[s] == k:
            d = detalle[s]
            print(f"  {s}")
            print(f"     fichero hoy : {', '.join(d['grafias'])}")
            print(f"     celdas      : {d['celdas']} ({d['celdas_ausencia']} de ausencia) "
                  f"{d['refs_ausencia'][:3]}")
            print(f"     familia YA publicada por la KB: {d['familias_ya_publicadas'] or '— NINGUNA —'}")
    print()
json.dump({"clase": clase, "detalle": detalle}, open("compose/code/p143-caducidad/clase143.json", "w"),
          indent=1, ensure_ascii=False)
