#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasada 145 — `145-P4`: parte en dos las filas con DOS repositorios (`Receta P144-1`).

Cada fila nueva lleva SU licencia LEIDA de SU fichero por `sonda145.sh` (11 repos, 16 grafias
x 2 ramas, y la rama por defecto resuelta por `git ls-remote --symref` — `workspaces-frontend`
vive en `develop`, no en `main`).

🔴 `agents/top.md:8090` NO SE PARTE: su segundo slug es una referencia cruzada
(«No confundir con ...»), no un componente. `Receta P144-1` prescribio partir cinco filas y
una de las cinco no es un par. Se deja dicho y no se toca.

Control mecanico: el numero de `|` de cada fila nueva == el del separador de SU tabla, y el
fichero gana exactamente tantas lineas como repositorios se separan.
"""
import json, sys

EDICIONES = [
 {"f": "repos/foundations.md", "i": 797, "pipes": 4, "nuevas": [
   "| [AccessMap/accessmap](https://github.com/AccessMap/accessmap) | El router accesible más citado en la literatura. 🔴 **Sin concesión: 0 de 32 rutas** (16 grafías × `main`/`master`, rama por defecto `main` resuelta por `git ls-remote --symref`, pasada 145). Sin push desde 2023-12. | `TaskarCenterAtUW/AccessMap` (GPL-3.0+, vivo) — el proyecto se mudó, no murió. |",
   "| [AccessMap/accessmap-webapp](https://github.com/AccessMap/accessmap-webapp) | La webapp del par anterior, fila propia desde la 145. 🔴 **Sin concesión: 0 de 32 rutas** (rama por defecto `master`, pasada 145). Sin push desde 2023-04. 27 repos en la org, la mayoría sin licencia. | Igual que su hermano: `TaskarCenterAtUW/AccessMap`. |"]},
 {"f": "verticals/solutions.md", "i": 3318, "pipes": 6, "nuevas": [
   "| **Esquemas normativos IWXXM** | [wmo-im/iwxxm](https://github.com/wmo-im/iwxxm) | 🔴 **SIN CONCESIÓN — 0 de 32 rutas, verificado por fichero propio en la 145** (rama por defecto `master`) | artefactos de datos que se vendorizan | 🔴 **Y son los que la norma OBLIGA a usar.** Sin permiso expreso: se leen para entender el modelo, no se redistribuyen en un entregable |",
   "| **Tablas BUFR4** | [wmo-im/BUFR4](https://github.com/wmo-im/BUFR4) | ✅ **MIT** — `master/LICENSE.md`, **1.083 B leídos en la 145**, *«The MIT License (MIT) Copyright © 2020-2024»* | artefactos de datos que se vendorizan | ✅ Usable y redistribuible. **Fila propia desde la 145: el `MIT (1.083 B)` que la celda vieja publicaba era SUYO, no de IWXXM** (`144-D3` cerrado con los dos blobs leídos por separado) |"]},
 {"f": "verticals/solutions.md", "i": 3372, "pipes": 5, "nuevas": [
   "| [`DATEX-II-EU/datexiimodel`](https://github.com/DATEX-II-EU/datexiimodel) | el **modelo UML oficial** del estándar | 🔴 **SIN FICHERO DE LICENCIA — 0 de 32 rutas** (rama por defecto `main`, re-verificado en la 145 con fichero propio) | ⚠️ **no es una plataforma: es un documento sin permiso expreso.** Se lee para entender el modelo; lo que se consume son los XSD que publica cada NAP |",
   "| [`DATEX-II-EU/Extensions`](https://github.com/DATEX-II-EU/Extensions) | las **extensiones oficiales** del estándar, fila propia desde la 145 | 🔴 **SIN FICHERO DE LICENCIA — 0 de 32 rutas** (rama por defecto `main`) | ⚠️ Mismo veredicto que el modelo, y ahora con sujeto propio: **la ausencia es de LOS DOS, medida por separado** |"]},
 {"f": "verticals/solutions.md", "i": 5484, "pipes": 4, "nuevas": [
   "| [`TaskarCenterAtUW/workspaces-backend`](https://github.com/TaskarCenterAtUW/workspaces-backend) (4★) | ✅ **`main/LICENSE.template` → MIT íntegra, 1.074 B leídos en la 145** (*«Copyright (c) 2024 Luciano Garbarino»*) | usable; es **la mitad servidora** del stack |",
   "| [`TaskarCenterAtUW/workspaces-frontend`](https://github.com/TaskarCenterAtUW/workspaces-frontend) | 🔴 **SIN CONCESIÓN.** La 145 lo sondeó en `main`, `master` **y `develop` — que es su rama por defecto real** (`git ls-remote --symref`) — y en las 9 grafías de `develop`: **0 de 41 rutas** | 🔴 **La mitad cliente del stack NO es redistribuible.** Fila propia desde la 145: el par era asimétrico y la celda única lo escondía en una subordinada |"]},
]

NO_SE_PARTE = {"f": "agents/top.md", "i": 8090,
               "motivo": "el segundo slug es una REFERENCIA CRUZADA («No confundir con "
                         "alibaba-flyai/flyai-skill»), no un componente del par. "
                         "`Receta P144-1` prescribio partir cinco filas y esta no es un par."}

res = {"partidas": [], "no_partidas": [NO_SE_PARTE], "controles": []}
# agrupar por fichero y aplicar de ABAJO hacia ARRIBA para no mover los indices
por_f = {}
for e in EDICIONES:
    por_f.setdefault(e["f"], []).append(e)

for f, eds in por_f.items():
    L = open(f, encoding="utf-8").read().split("\n")
    antes_lineas = len(L)
    for e in sorted(eds, key=lambda x: -x["i"]):
        vieja = L[e["i"] - 1]
        p_vieja = vieja.count("|")
        p_nuevas = [n.count("|") for n in e["nuevas"]]
        bien = (p_vieja == e["pipes"]) and all(p == e["pipes"] for p in p_nuevas)
        res["controles"].append({"ref": f"{f}:{e['i']}", "pipes_separador": e["pipes"],
                                 "pipes_fila_vieja": p_vieja, "pipes_filas_nuevas": p_nuevas,
                                 "ok": bien})
        print(f"{'OK ' if bien else '🔴 '} {f}:{e['i']}  separador={e['pipes']}  "
              f"vieja={p_vieja}  nuevas={p_nuevas}")
        if not bien:
            print("   🔴 el numero de columnas NO cuadra — esta fila NO se toca")
            continue
        L[e["i"] - 1 : e["i"]] = e["nuevas"]
        res["partidas"].append(f"{f}:{e['i']}")
    despues_lineas = len(L)
    ganadas = despues_lineas - antes_lineas
    esperadas = sum(len(e["nuevas"]) - 1 for e in eds
                    if f"{f}:{e['i']}" in res["partidas"])
    print(f"   {f}: {antes_lineas} -> {despues_lineas} lineas  (+{ganadas}, esperado +{esperadas})"
          f"  {'OK' if ganadas == esperadas else '🔴'}")
    res["controles"].append({"fichero": f, "lineas_antes": antes_lineas,
                             "lineas_despues": despues_lineas,
                             "ganadas": ganadas, "esperadas": esperadas,
                             "ok": ganadas == esperadas})
    if ganadas != esperadas:
        print("   🔴 NO SE ESCRIBE"); sys.exit(1)
    open(f, "w", encoding="utf-8").write("\n".join(L))

res["cota_145_P4"] = len(res["partidas"])
print(f"\n=== `145-P4` MEDIDO: {len(res['partidas'])} de 5 filas partidas "
      f"conservando el numero de columnas ===")
print(f"    (sellado: 5 de 5 · ACIERTO [4,5] · REFUTADA [0,3])")
print(f"    NO partida: agents/top.md:8090 — {NO_SE_PARTE['motivo']}")
json.dump(res, open("compose/code/p145-denominador/parte145.json", "w"), indent=1, ensure_ascii=False)
