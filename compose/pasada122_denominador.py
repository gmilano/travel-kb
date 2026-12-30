#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""122-P3 (travel). CERO RED. Re-deriva el denominador de la nominacion 1.

La 121 publico 41 afirmaciones `Nombre (LICENCIA)` sin URL con 11 de ruido declarado.
Cota sellada: el denominador REAL es <= 20 de 41.

Criterio de EXCLUSION, declarado antes de contar:
 (a) el "nombre" ES la licencia misma  -> `The MIT License`, `Copyleft`, `COPYLEFT`
 (b) sustantivo comun o fragmento de frase, no un nombre de proyecto
 (c) el nombre no es resoluble a un repositorio (es una norma, un organismo, un pais)
Lo que QUEDA es una afirmacion de licencia sobre un PROYECTO, sin URL que la sostenga.
"""
import json, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(RAIZ, "compose/pasada121_prosa_sin_url.json"), encoding='utf-8'))

ES_LA_LICENCIA = {"The MIT License", "Copyleft", "COPYLEFT"}
NO_ES_PROYECTO = {"Server", "COVID", "Caro", "Elegir Kamra", "Verlustmeldung", "DIGO"}
ORGANISMO_O_NORMA = {"UIC", "IATA-Cargo", "OTP"}   # OTP = One Time Password / organismo, ambiguo

filas = d.get("detalle", [])
clas = {"EXCLUIDA_es_la_licencia": [], "EXCLUIDA_no_es_proyecto": [],
        "EXCLUIDA_organismo_o_norma": [], "REAL": []}
for f in filas:
    n = f.get("nombre", "")
    if n in ES_LA_LICENCIA:      clas["EXCLUIDA_es_la_licencia"].append(f)
    elif n in NO_ES_PROYECTO:    clas["EXCLUIDA_no_es_proyecto"].append(f)
    elif n in ORGANISMO_O_NORMA: clas["EXCLUIDA_organismo_o_norma"].append(f)
    else:                        clas["REAL"].append(f)

reales = sorted({f["nombre"] for f in clas["REAL"]})
out = {"CERO_RED": True, "instrumento": "122-P3",
       "total_121": d.get("AFIRMACIONES_DE_LICENCIA_SIN_URL"),
       "nombres_distintos_121": d.get("nombres_distintos"),
       "filas_en_detalle": len(filas),
       "excluidas": {k: len(v) for k, v in clas.items() if k.startswith("EXCL")},
       "DENOMINADOR_REAL_filas": len(clas["REAL"]),
       "DENOMINADOR_REAL_nombres_distintos": len(reales),
       "nombres_reales": reales,
       "cota_sellada": "<= 20 de 41",
       "veredicto": "ACIERTO" if len(clas["REAL"]) <= 20 else "REFUTADA",
       "detalle_real": [{"nombre": f["nombre"], "licencia_afirmada": f.get("licencia_afirmada"),
                         "donde": "%s:%s" % (f["fichero"], f["linea"])} for f in clas["REAL"]]}
print(json.dumps(out, ensure_ascii=False, indent=1))
