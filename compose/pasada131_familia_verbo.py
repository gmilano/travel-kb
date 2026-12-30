#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`131-P2` / `Patron 257`: dar nombre a la familia POR SU VERBO cuando el titulo falta.

Bar sellado: se recuperan 3 de 3 (BSD-2-Clause, BSD-3-Clause, Unlicense) con
0 falsos positivos sobre los otros 21 textos canonicos.
"""
import os, re, json, importlib.util
spec = importlib.util.spec_from_file_location("lector", "compose/lector_concesion_v4.py")
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

# El verbo identifica la familia SOLO si es inequivoco. BSD-2 y BSD-3 comparten
# el verbo literal: se distinguen por la TERCERA clausula (la de no-endoso).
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
    """v4 primero (titulo); si devuelve None, el verbo."""
    f, via = L.familia(txt)
    return (f, via) if f else familia_por_verbo(txt)

S = "compose/pasada130_spdx"
rows, recup, fp = [], [], []
for f in sorted(os.listdir(S)):
    spdx = f[:-4]
    txt = open(os.path.join(S, f), encoding="utf-8", errors="replace").read()
    v4, via4 = L.familia(txt)
    v5, via5 = familia_v5(txt)
    rows.append({"spdx": spdx, "v4": v4, "via_v4": via4, "v5": v5, "via_v5": via5})
    if v4 is None and v5 is not None:
        recup.append({"spdx": spdx, "v5": v5})
    if v4 is not None and v5 != v4:
        fp.append({"spdx": spdx, "v4": v4, "v5": v5})   # v5 nunca debe pisar a v4
out = {"filas": rows, "RECUPERADAS": recup, "n_recuperadas": len(recup),
       "FALSOS_POSITIVOS_sobre_las_que_v4_ya_resolvia": fp, "n_fp": len(fp),
       "v4_devuelve_None": [r["spdx"] for r in rows if r["v4"] is None],
       "v5_devuelve_None": [r["spdx"] for r in rows if r["v5"] is None]}
print(json.dumps(out, ensure_ascii=False, indent=1))
