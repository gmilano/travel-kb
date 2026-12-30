#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`132-P2` (familia_v5 FUERA DE MUESTRA) y `132-P3` (pertenencia al corpus). CERO RED."""
import json, os, re, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(AQUI, "lector_concesion_v4.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

NO_ENDOSO = (r'[Nn]either the name of .{0,120}?nor the names of its contributors '
             r'may be used to endorse')
VERBO_FAMILIA = [
 ("Unlicense", r'free and unencumbered software released into the public domain'),
 ("BSD", r'Redistribution and use in source and binary forms.{0,200}?are permitted'),
]

def familia_por_verbo(txt):
    for nom, pat in VERBO_FAMILIA:
        if re.search(pat, txt, re.S | re.I):
            if nom == "BSD":
                return ("BSD-3" if re.search(NO_ENDOSO, txt, re.S) else "BSD-2"), "VERBO"
            return nom, "VERBO"
    return None, "NINGUNO"

def familia_v5(txt):
    f, via = L.familia(txt)
    return (f, via) if f else familia_por_verbo(txt)

CUERPOS = os.path.join(AQUI, "pasada128_cuerpos")
EN_MUESTRA = {"spdx_license-list-data__main__text_BSD-3-Clause.txt",
              "spdx_license-list-data__main__text_Unlicense.txt"}

# las 9 celdas con familia None, recalculadas (no heredadas)
nueve = []
for f in sorted(os.listdir(CUERPOS)):
    ruta = os.path.join(CUERPOS, f)
    if not os.path.isfile(ruta):
        continue
    t = open(ruta, encoding="utf-8", errors="replace").read()
    if L.familia(t)[0] is None:
        nueve.append((f, t))

out = {"n_celdas_familia_None": len(nueve)}

# ---- 132-P2
fuera, dentro = [], []
for f, t in nueve:
    v5, via5 = familia_v5(t)
    reg = {"fichero": f, "familia_v5": v5, "via": via5}
    (dentro if f in EN_MUESTRA else fuera).append(reg)
out["P2"] = {
    "EN_MUESTRA_control_positivo": dentro,
    "control_positivo_PASA": all(r["familia_v5"] is not None for r in dentro)
                              and len(dentro) == 2,
    "FUERA_DE_MUESTRA": fuera,
    "n_fuera_de_muestra": len(fuera),
    "n_recuperadas_fuera_de_muestra": sum(1 for r in fuera if r["familia_v5"]),
}

# ---- 132-P3: ¿contiene CONCESION el cuerpo? (se lee, no se deduce del nombre)
p3 = []
for f, t in nueve:
    ok, v, q, neg = L.concede(t)
    # ¿hay ALGUN verbo de otorgamiento, con el arreglo de salto de linea incluido?
    v_dotall = [n for n, p in L.VERBO_OTORGA if re.search(p, t, re.M | re.S)]
    p3.append({
        "fichero": f,
        "bytes": len(t.encode()),
        "CONCEDE_v4": ok,
        "verbos_v4": v,
        "verbos_con_dotall": v_dotall,
        "punteros": q,
        "SIN_CONCESION_ALGUNA": not v_dotall,
    })
out["P3"] = {
    "detalle": p3,
    "n_sin_concesion_alguna": sum(1 for r in p3 if r["SIN_CONCESION_ALGUNA"]),
    "n_con_concesion": sum(1 for r in p3 if not r["SIN_CONCESION_ALGUNA"]),
}
print(json.dumps(out, indent=1, ensure_ascii=False))
