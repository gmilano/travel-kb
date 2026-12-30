#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`131-P3`: la UNIDAD decide el numero (`Patron 244`, `Patron 260`).

Cuenta 7.047 en CUATRO unidades distintas sobre los OCHO ficheros de contenido:
ocurrencias, lineas, CELDAS de tabla, y celdas con huella sha256.
"""
import re, json, os
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]
PAT = re.compile(r'7\.047')
SHA = re.compile(r'\b[0-9a-f]{12,64}\b')

occ = lin = 0
celdas, celdas_sha, en_prosa = [], [], []
for fn in FICHEROS:
    for i, l in enumerate(open(fn, encoding="utf-8"), 1):
        n = len(PAT.findall(l))
        if not n:
            continue
        occ += n; lin += 1
        if l.lstrip().startswith("|"):
            # una FILA de tabla: se parte en celdas y se cuentan las que llevan el token
            cs = [c for c in l.strip().strip("|").split("|") if PAT.search(c)]
            for c in cs:
                celdas.append({"fichero": fn, "linea": i, "celda": c.strip()[:90]})
                if SHA.search(l):
                    celdas_sha.append({"fichero": fn, "linea": i})
        else:
            en_prosa.append({"fichero": fn, "linea": i, "n": n})

out = {"UNIDAD_ocurrencias": occ, "UNIDAD_lineas": lin,
       "UNIDAD_celdas_de_tabla": len(celdas),
       "UNIDAD_celdas_con_sha256_en_la_fila": len(celdas_sha),
       "ocurrencias_en_PROSA": sum(p["n"] for p in en_prosa),
       "lineas_de_prosa": len(en_prosa), "celdas": celdas}
print(json.dumps(out, ensure_ascii=False, indent=1))
