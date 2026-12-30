#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepend de la pasada 123 en los dos trending.md (APPEND-ONLY, seccion nueva ARRIBA).

Convencion MEDIDA de `travel`: la seccion nueva va EN LA LINEA de la primera
cabecera `## 2026-...` existente, empujandola hacia abajo. Se VERIFICA que esa
linea es la cabecera esperada antes de escribir; si no, ABORTA.
"""
import json, re, sys

PLAN = [("agents/trending.md", "/tmp/p123/ag_trend.md"),
        ("repos/trending.md", "/tmp/p123/rp_trend.md")]
out = []
for ruta, fsec in PLAN:
    lineas = open(ruta, encoding="utf-8").read().split("\n")
    idx = next((i for i, l in enumerate(lineas) if re.match(r'^## 20\d\d-\d\d-\d\d', l.strip())), None)
    if idx is None:
        print(json.dumps({"ABORTADO": True, "fichero": ruta, "razon": "sin cabecera ## fecha"})); sys.exit(1)
    if "pasada 122" not in lineas[idx]:
        print(json.dumps({"ABORTADO": True, "fichero": ruta, "linea": idx+1,
                          "esperaba_pasada_122_en": lineas[idx][:90]}, ensure_ascii=False)); sys.exit(1)
    sec = open(fsec, encoding="utf-8").read().rstrip("\n").split("\n")
    antes = len(lineas)
    lineas[idx:idx] = sec + [""]
    open(ruta, "w", encoding="utf-8").write("\n".join(lineas))
    out.append({"fichero": ruta, "cabecera_122_estaba_en_linea": idx+1,
                "lineas_insertadas": len(sec)+1, "antes": antes, "despues": len(lineas)})
print(json.dumps({"ABORTADO": False, "hecho": out}, ensure_ascii=False, indent=1))
