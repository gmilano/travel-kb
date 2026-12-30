#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 121: ninguna linea de CONTENIDO borrada en los ocho ficheros.
CERO RED. Compara el arbol de trabajo contra HEAD (el commit del SOBRE, 6d017b4).

120-D6, heredado como CRITERIO y no como codigo: la unica linea borrada admisible por
fichero es `updated:` del frontmatter, que esta pasada esta OBLIGADA a cambiar; git
cuenta una modificacion como 1 borrada + 1 anadida. Una puerta que no distingue
modificacion de borrado acusa al flujo que viene a proteger.

121: se anade una comprobacion que la 120 no tenia -- que los dos `trending.md` hayan
crecido por PREPEND y no por reescritura, verificando que la cabecera fechada de la
pasada ANTERIOR sigue presente (append-only de verdad, no de palabra).
"""
import subprocess, json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OCHO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
res, mal = {}, []
for f in OCHO:
    d = subprocess.run(["git","-C",RAIZ,"diff","--numstat","HEAD","--",f],
                       capture_output=True, text=True).stdout.strip()
    if not d:
        res[f] = {"anadidas":0,"borradas":0}; mal.append(f+" (SIN CAMBIOS)"); continue
    a,b,_ = d.split('\t',2)
    dif = subprocess.run(["git","-C",RAIZ,"diff","--unified=0","HEAD","--",f],
                         capture_output=True, text=True).stdout
    borradas = [l[1:] for l in dif.splitlines()
                if l.startswith('-') and not l.startswith('---')]
    solo_fm = all(l.startswith('updated: ') for l in borradas)
    res[f] = {"anadidas":int(a),"borradas":int(b),"lineas_borradas":borradas,
              "solo_es_la_fecha_del_frontmatter":solo_fm}
    if not solo_fm: mal.append(f+" (borra CONTENIDO: %s)" % borradas[:3])
    if len(borradas) > 1: mal.append(f+" (%d borradas, se esperaba <= 1)" % len(borradas))

# APPEND-ONLY de verdad en los dos trending: la cabecera de la 120 debe seguir ahi
APPEND_ONLY = {}
for f in ("agents/trending.md","repos/trending.md"):
    txt = open(os.path.join(RAIZ,f),encoding='utf-8').read()
    hay_120 = "pasada 120" in txt
    hay_121 = "pasada 121" in txt
    i120 = txt.find("pasada 120"); i121 = txt.find("pasada 121")
    APPEND_ONLY[f] = {"conserva_la_seccion_de_la_120": hay_120,
                      "tiene_la_de_la_121": hay_121,
                      "la_121_esta_POR_ENCIMA_de_la_120": (0 <= i121 < i120)}
    if not (hay_120 and hay_121 and 0 <= i121 < i120):
        mal.append(f+" (no es APPEND-ONLY con la 121 arriba)")

# controles del criterio en los dos sentidos (obligacion 140)
ctrl_pos = all(l.startswith('updated: ') for l in ["updated: 2026-12-30"])
ctrl_neg = all(l.startswith('updated: ') for l in ["## Patron 224 -- una cabecera real"])
ctrl_ve_el_sello = bool(subprocess.run(["git","-C",RAIZ,"diff","--numstat","HEAD~1","HEAD"],
                                      capture_output=True, text=True).stdout.strip())

out = {"CERO_RED": True, "pasada": 121, "por_fichero": res,
       "total_anadidas": sum(v["anadidas"] for v in res.values()),
       "TOTAL_BORRADAS": sum(v["borradas"] for v in res.values()),
       "BORRADAS_QUE_SON_CONTENIDO": sum(
           0 if v.get("solo_es_la_fecha_del_frontmatter") else v["borradas"]
           for v in res.values()),
       "APPEND_ONLY_de_los_dos_trending": APPEND_ONLY,
       "criterio": "la unica borrada por fichero puede ser `updated:` del frontmatter (120-D6)",
       "PUERTA": "ABIERTA" if not mal else "CERRADA", "incidencias": mal,
       "control_positivo_frontmatter_pasa_espera_True": ctrl_pos,
       "control_negativo_cabecera_real_NO_pasa_espera_False": ctrl_neg,
       "control_el_operador_ve_el_commit_del_sello": ctrl_ve_el_sello}
print(json.dumps(out, ensure_ascii=False, indent=1))
sys.exit(0 if not mal else 1)
