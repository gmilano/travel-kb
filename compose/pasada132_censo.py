#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Censo PREVIO AL SELLO — pasada 132 (`travel`). CERO RED.

Mide la POBLACION de las nominaciones 1, 2 y 3 ANTES de sellar las cotas, como
exige `131-M1`: una cota sellada contra una premisa no medida no mide nada.

No decide ningun veredicto: cuenta denominadores.
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import importlib.util

spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(AQUI, "lector_concesion_v4.py"))
lector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lector)

CUERPOS = os.path.join(AQUI, "pasada128_cuerpos")
SPDX = os.path.join(AQUI, "pasada130_spdx")

out = {}

# ---- M1: la poblacion de la nominacion 2 = cuerpos cacheados con familia None
cuerpos = sorted(os.listdir(CUERPOS))
filas = []
for f in cuerpos:
    ruta = os.path.join(CUERPOS, f)
    if not os.path.isfile(ruta):
        continue
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    fam, via = lector.familia(txt)
    ok, v, q, g = lector.concede(txt)
    repo = re.sub(r'__[^_]*__.*$', '', f)
    filas.append({"fichero": f, "repo": repo, "familia": fam, "via": via,
                  "concede": ok, "n_verbos": len(v)})

sin_fam = [x for x in filas if x["familia"] is None]
repos_sin_fam = sorted({x["repo"] for x in sin_fam})
out["M1"] = {
    "cuerpos_totales": len(filas),
    "repos_distintos": len({x["repo"] for x in filas}),
    "cuerpos_familia_None": len(sin_fam),
    "repos_con_al_menos_un_cuerpo_sin_familia": len(repos_sin_fam),
    "ficheros_sin_familia": [x["fichero"] for x in sin_fam],
    "de_esos_que_SI_conceden": sum(1 for x in sin_fam if x["concede"]),
    "de_esos_que_NO_conceden": sum(1 for x in sin_fam if not x["concede"]),
}

# ---- M2: premisa de la nominacion 1 (ODbL). Que verbos disparan HOY.
odbl = open(os.path.join(SPDX, "ODbL-1.0.txt"), encoding="utf-8",
            errors="replace").read()
fam_o, via_o = lector.familia(odbl)
ok_o, v_o, q_o, g_o = lector.concede(odbl)
out["M2"] = {
    "bytes": len(odbl),
    "familia": fam_o, "via": via_o,
    "concede": ok_o,
    "verbos_que_disparan": v_o,
    "punteros": q_o,
    "negaciones": g_o,
    "n_patrones_VERBO_OTORGA": len(lector.VERBO_OTORGA),
}

# ---- M2b: los 24 canonicos, estado HOY (denominador de cualquier anti-regresion)
canon = {}
for f in sorted(os.listdir(SPDX)):
    if not f.endswith(".txt"):
        continue
    t = open(os.path.join(SPDX, f), encoding="utf-8", errors="replace").read()
    fam, via = lector.familia(t)
    ok, v, q, g = lector.concede(t)
    canon[f[:-4]] = {"familia": fam, "concede": ok, "n_verbos": len(v)}
out["M2b"] = {
    "n": len(canon),
    "no_conceden_HOY": sorted([k for k, x in canon.items() if not x["concede"]]),
    "familia_None_HOY": sorted([k for k, x in canon.items() if x["familia"] is None]),
    "detalle": canon,
}

print(json.dumps(out, indent=1, ensure_ascii=False))
