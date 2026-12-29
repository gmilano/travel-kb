#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""118-P2a -- re-escritura SELECTIVA de las filas obsoletas, con auditoria.

El censo (`pasada118_medida_local.json`) trajo 24 coincidencias. NO son 24 filas a
corregir: el control del operador (obligacion 140) ya dijo al sellar que el mismo patron
casa la ausencia escrita en la celda de DESCRIPCION y la ausencia referida a OTRO
repositorio (`117-D3`). Por eso cada fila se clasifica a mano, con fichero y linea, y
SOLO se re-escribe la clase (a).

🔴 Un `sed` sobre las 24 habria estropeado la tabla de correcciones de la 117 y la fila
   de `pyIBISv2`, cuya ausencia es de OTRO repositorio.

Cada edicion se verifica RELEYENDO EL FICHERO (115-D8): se comprueba que la linea
esperada esta ANTES y que la nueva esta DESPUES, por igualdad de cadena, no de palabra.
"""
import json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTA = "🔧 corregido pasada 118"

# ------- CLASIFICACION DE LAS 24, a mano, con su motivo -------
CLASIF = {
 "a_obsoleta": [("agents/top.md",1855),("agents/top.md",5434),("agents/top.md",6177),
                ("agents/top.md",7726),("agents/top.md",8052),("agents/trending.md",1399),
                ("agents/trending.md",1973),("agents/trending.md",2573),
                ("verticals/solutions.md",2609)],
 "b_correcta_se_ANOTA_no_se_reescribe": [("repos/foundations.md",3557),
                ("agents/top.md",7439),("repos/foundations.md",5260),("repos/foundations.md",7164)],
 "c_la_ausencia_es_de_OTRA_celda_o_de_OTRO_repositorio": [("repos/trending.md",227)],
 "d_es_la_TABLA_DE_CORRECCIONES_de_la_117_y_decirlo_es_su_funcion":
               [("agents/top.md",8104),("agents/top.md",8105),("agents/top.md",8106),
                ("agents/top.md",8107),("agents/top.md",8108),("agents/top.md",8109),
                ("agents/top.md",8110),("agents/top.md",8111),
                ("intel/market.md",13712),("intel/market.md",13713)],
}

TO = "**MIT declarado SOLO en `master/package.json` · 1116 B** · 🔴 **sin fichero de concesión y SIN AVISO DE COPYRIGHT en ninguna ruta ⇒ familia declarada, TITULAR DESCONOCIDO** (`118-P2`)"

EDICIONES = [
 ("agents/top.md", 1855, "**sin licencia**", TO),
 ("agents/top.md", 5434, "🔴 **ninguna**", TO),
 ("agents/top.md", 5434, "🔴 **SIN LICENCIA ⇒ NO IMPORTAR**",
  f"⚠️ **IMPORTABLE CON RESERVA: MIT en `master/package.json`, titular desconocido** ({NOTA})"),
 ("agents/top.md", 6177, "🔴 **NOASSERTION**", "🔴 **NOASSERTION** (API) · ✅ **MIT** (fichero)"),
 ("agents/top.md", 6177, "**sin concesión: no incorporable**",
  f"**MIT en `master/package.json` 1116 B, sin aviso de copyright: incorporable con reserva** ({NOTA})"),
 ("agents/top.md", 7726, "**SIN concesión** en 20 × 2 · **ya está en 6 ficheros**",
  f"✅ **MIT en `master/package.json` 1116 B** · sin fichero de concesión en 52+2 rutas · **ya está en 6 ficheros** ({NOTA})"),
 ("agents/top.md", 7726, "⬜ ya inventariado, sin licencia", "⬜ ya inventariado, **MIT por manifiesto**"),
 ("agents/top.md", 8052, "🔴 **SIN concesión en 52 rutas** (la API también dice `null`)",
  f"✅ **MIT en `master/package.json` · 1116 B**; 🔴 sin fichero de concesión en 52 rutas y **sin aviso de copyright** (la API dice `null`) ({NOTA})"),
 ("agents/top.md", 8052, "🔴 **NO USABLE en un entregable: se publica la fila para que nadie la vuelva a buscar, con el motivo al lado**",
  "⚠️ **USABLE CON RESERVA:** la familia está declarada en el manifiesto y el **titular no lo está**; para un entregable eso se resuelve pidiendo al autor un `LICENSE` con su aviso, no descartando el repositorio"),
 ("agents/trending.md", 1399, "*«sin licencia ⇒ NO IMPORTAR»*",
  f"*«sin licencia ⇒ NO IMPORTAR»* ⇒ 🔧 **FALSO: MIT en `master/package.json` 1116 B** ({NOTA})"),
 ("agents/trending.md", 1973, "🔴 **NOASSERTION** | 36 | 2026-04-02 | Sin concesión",
  f"🔴 **NOASSERTION** (API) · ✅ **MIT** (fichero) | 36 | 2026-04-02 | **MIT en `master/package.json`, titular desconocido** ({NOTA})"),
 ("agents/trending.md", 2573, "🔴 **ninguna**", "✅ **MIT** (`master/package.json`)"),
 ("agents/trending.md", 2573, "**no importable, sin licencia**",
  f"**MIT por manifiesto, sin aviso de copyright** ({NOTA})"),
 ("verticals/solutions.md", 2609, "🔴 **SIN LICENCIA** (4 ramas × 13 nombres)",
  f"✅ **MIT en `master/pyproject.toml` · 1343 B** · 🔴 sin fichero de concesión en 4 ramas × 13 nombres y **sin aviso de copyright** ({NOTA})"),
 ("verticals/solutions.md", 2609, "**Vivo, pertinente y sin concesión de uso.**",
  "**Vivo, pertinente, y con la familia declarada en el manifiesto: el titular es lo que falta.**"),
 # clase (b): la fila vieja TENIA RAZON y la 117 la "corrigio" mal => se ANOTA, no se reescribe
 ("repos/foundations.md", 3557, "Sin concesión del autor (modo 39.º).",
  "Sin concesión del autor (modo 39.º). ✅ **`118-P2` lo CONFIRMA leyendo el fichero: `main/license.txt` 1114 B es MIT y su aviso dice *«Copyright (c) 2014 - 2017, British Columbia Institute of Technology»* — el titular es BCIT (CodeIgniter), NO el dueño, y las fechas son anteriores al repositorio. 🔴 La «corrección» de la 117, que lo archivó como MIT liso, era el error.**"),
]

res = {"CLASIFICACION": {k: len(v) for k, v in CLASIF.items()},
       "total_clasificado": sum(len(v) for v in CLASIF.values()),
       "PRECISION_DE_MI_OPERADOR_pct": round(100.0 * len(CLASIF["a_obsoleta"]) /
                                             sum(len(v) for v in CLASIF.values()), 1),
       "ediciones": []}

for fichero, linea, antes, despues in EDICIONES:
    p = os.path.join(RAIZ, fichero)
    lineas = open(p, encoding="utf-8").read().split("\n")
    i = linea - 1
    presente = antes in lineas[i]
    if presente:
        lineas[i] = lineas[i].replace(antes, despues, 1)
        open(p, "w", encoding="utf-8").write("\n".join(lineas))
    # VERIFICACION RELEYENDO EL FICHERO (115-D8)
    releido = open(p, encoding="utf-8").read().split("\n")[i]
    res["ediciones"].append({
      "fichero": fichero, "linea": linea,
      "la_cadena_esperada_estaba": presente,
      "la_nueva_esta_tras_releer": despues in releido,
      "la_vieja_ya_no_esta": (antes not in releido) if antes != despues else None,
    })

res["ediciones_aplicadas"] = sum(1 for e in res["ediciones"] if e["la_nueva_esta_tras_releer"])
res["ediciones_FALLIDAS"] = [e for e in res["ediciones"] if not e["la_nueva_esta_tras_releer"]]
print(json.dumps(res, ensure_ascii=False, indent=1))
