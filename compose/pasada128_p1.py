#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 128 -- `128-P1`: los controles positivos NO re-juzgan.

Se re-juzgan las 29 filas CONCESION con el MISMO lector y se compara contra
`pasada127_reenumera.json`. Si algo cambia, el control mutó al instrumento.
"""
import os, sys, json, csv
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
import lector_concesion_v3 as L
import pasada128_estilos as E

prev = json.load(open(os.path.join(R, "pasada127_reenumera.json"), encoding="utf-8"))
dejan_127 = {f["slug"] + "/" + f["ruta"] for f in prev["las_que_dejan"]}

filas = list(csv.DictReader(open(os.path.join(R, "pasada125_cardinalidad.tsv"),
                                 encoding="utf-8"), delimiter="\t"))
conc = [f for f in filas if f["concede"] == "CONCESION"]
rech = [f for f in filas if f["concede"].startswith("NO_CONCESION")]

cambios = []
dejan_128, siguen_128 = [], []
for f in conc:
    txt, _ = E.cuerpo(f["slug"], f["rama"], f["ruta"])
    ok, v, q, g = L.concede(txt)
    k = f["slug"] + "/" + f["ruta"]
    (siguen_128 if ok else dejan_128).append(k)
    antes = k not in dejan_127          # True = concedia en la 127
    if antes != ok:
        cambios.append({"fila": k, "127_concedia": antes, "128_concede": ok})

print("=== `128-P1` ===")
print("127: dejan de conceder %d, siguen %d" % (prev["DEJAN_de_conceder"], prev["siguen_concediendo"]))
print("128: dejan de conceder %d, siguen %d" % (len(dejan_128), len(siguen_128)))
print()
print("de las 26 que CONCEDEN hoy, dejan de hacerlo: %d"
      % sum(1 for c in cambios if c["127_concedia"] and not c["128_concede"]))
print("de las 3 que NO conceden, pasan a conceder:   %d"
      % sum(1 for c in cambios if not c["127_concedia"] and c["128_concede"]))
print("cambios totales de veredicto: %d" % len(cambios))
for c in cambios:
    print("   🔴 %s" % c)

# las 5 rechazadas
pasan = []
for f in rech:
    txt, _ = E.cuerpo(f["slug"], f["rama"], f["ruta"])
    ok, v, _, _ = L.concede(txt)
    if ok: pasan.append({"fila": f["slug"] + "/" + f["ruta"], "verbos": v})
print()
print("de las 5 NO_CONCESION de la 125, CONCEDEN: %d (la 127 midió %d)"
      % (len(pasan), prev["de_las_5_CONCEDEN"]))
for p in pasan: print("   · %s -> %s" % (p["fila"], p["verbos"]))

json.dump({"dejan_128": dejan_128, "n_dejan_128": len(dejan_128),
           "n_siguen_128": len(siguen_128), "cambios_de_veredicto": cambios,
           "n_cambios": len(cambios), "de_las_5_conceden": pasan},
          open(os.path.join(R, "pasada128_p1.json"), "w"), indent=1, ensure_ascii=False)
