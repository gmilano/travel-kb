#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""¿El arreglo del salto de linea debe ser GLOBAL o solo del verbo BSD?
Se MIDE sobre los 24 canonicos + los 81 cuerpos de la 128 + los nuevos de la 132.
Un arreglo general solo se acepta si no cambia NINGUN veredicto a peor.
"""
import json, os, re, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(AQUI, "lector_concesion_v4.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

BSD = r'Redistribution and use in source and binary forms.{0,200}?are permitted'

def verdicts(t):
    v_base = [n for n, p in L.VERBO_OTORGA if re.search(p, t, re.M)]
    v_bsd  = [n for n, p in L.VERBO_OTORGA
              if re.search(p, t, re.M | (re.S if p == BSD else 0))]
    v_glob = [n for n, p in L.VERBO_OTORGA if re.search(p, t, re.M | re.S)]
    return bool(v_base), bool(v_bsd), bool(v_glob), v_glob

corpora = {"canonicos": os.path.join(AQUI, "pasada130_spdx"),
           "cuerpos128": os.path.join(AQUI, "pasada128_cuerpos"),
           "cuerpos132": os.path.join(AQUI, "pasada132_cuerpos")}
out = {}
for nom, d in corpora.items():
    if not os.path.isdir(d):
        continue
    reg = {"n": 0, "base_vs_bsd": [], "bsd_vs_global": []}
    for f in sorted(os.listdir(d)):
        ruta = os.path.join(d, f)
        if not os.path.isfile(ruta):
            continue
        t = open(ruta, encoding="utf-8", errors="replace").read()
        reg["n"] += 1
        b, s, g, vg = verdicts(t)
        if b != s:
            reg["base_vs_bsd"].append({"f": f, "base": b, "bsd": s})
        if s != g:
            reg["bsd_vs_global"].append({"f": f, "bsd": s, "global": g,
                                         "verbos_global": vg})
    out[nom] = reg
print(json.dumps(out, indent=1, ensure_ascii=False))
