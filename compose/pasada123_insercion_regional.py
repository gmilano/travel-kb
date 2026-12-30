#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional de la pasada 123 en intel/market.md.

Convencion MEDIDA de `travel` (no heredada): cada region recibe un bloque
`#### Añadido pasada NN (fecha) -- titular` JUSTO DESPUES de su cabecera
`### <Region>`. Vocabulario CERRADO: North America, EMEA, APAC, LATAM.

Se inserta de ABAJO ARRIBA para que los numeros de linea de las regiones
superiores sigan siendo validos durante la operacion. Se VERIFICA la cabecera
antes de tocar nada: si la linea esperada no es la cabecera esperada, ABORTA.
"""
import json, sys

RUTA = "intel/market.md"
PLAN = [("LATAM", 14211, "/tmp/p123/latam.md"),
        ("APAC", 9687, "/tmp/p123/apac.md"),
        ("EMEA", 4640, "/tmp/p123/emea.md"),
        ("North America", 562, "/tmp/p123/na.md")]

lineas = open(RUTA, encoding="utf-8").read().split("\n")
antes = len(lineas)

# 1) VERIFICAR TODAS las cabeceras ANTES de insertar nada.
for reg, n, _ in PLAN:
    real = lineas[n-1].strip()
    if real != "### %s" % reg:
        print(json.dumps({"ABORTADO": True, "region": reg, "linea": n,
                          "esperaba": "### %s" % reg, "encontro": real[:80]},
                         ensure_ascii=False)); sys.exit(1)

# control: `## Opportunities by region` en 560 y `## Posicionamiento Globant` en 19229
ctrl = {"opportunities_560": lineas[559].strip() == "## Opportunities by region",
        "posicionamiento_19229": lineas[19228].strip().startswith("## Posicionamiento Globant")}
if not all(ctrl.values()):
    print(json.dumps({"ABORTADO": True, "control": ctrl}, ensure_ascii=False)); sys.exit(1)

# 2) Insertar de ABAJO ARRIBA.
hecho = []
for reg, n, f in PLAN:
    bloque = open(f, encoding="utf-8").read().rstrip("\n").split("\n")
    lineas[n:n] = [""] + bloque          # tras la cabecera, con una linea en blanco
    hecho.append({"region": reg, "cabecera_en": n, "lineas_insertadas": len(bloque)+1})

open(RUTA, "w", encoding="utf-8").write("\n".join(lineas))

# 3) Re-medir los punteros para la pasada 124.
nuevo = open(RUTA, encoding="utf-8").read().split("\n")
punt = {}
for i, l in enumerate(nuevo, 1):
    s = l.strip()
    for reg in ("North America", "EMEA", "APAC", "LATAM"):
        if s == "### %s" % reg and reg not in punt: punt[reg] = i
    if s.startswith("## Posicionamiento Globant") and "Posicionamiento Globant" not in punt:
        punt["Posicionamiento Globant"] = i
    if s == "## Opportunities by region" and "Opportunities by region" not in punt:
        punt["Opportunities by region"] = i

print(json.dumps({"ABORTADO": False, "controles_previos": ctrl, "insertado": hecho,
                  "lineas_antes": antes, "lineas_despues": len(nuevo),
                  "PUNTERO_REGIONAL_PARA_LA_124": punt}, ensure_ascii=False, indent=1))
