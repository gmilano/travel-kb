#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 120: ninguna linea de CONTENIDO borrada en los ocho ficheros.
CERO RED. Compara el arbol de trabajo contra HEAD (el commit del sobre).

120-D6: la primera version exigia CERO borradas y suspendio los OCHO ficheros. Las ocho
"borradas" eran la linea `updated: 2026-12-29` del frontmatter, que esta pasada esta
OBLIGADA a cambiar: git cuenta una modificacion como 1 borrada + 1 anadida. El criterio
correcto no es "cero borradas", es "la UNICA linea borrada es la fecha del frontmatter".
Misma familia que la puerta de la 118, que suspendio 132 cabeceras de tabla legitimas:
una puerta que no distingue modificacion de borrado acusa al flujo que viene a proteger.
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
        res[f] = {"anadidas":0,"borradas":0}; mal.append(f+" (sin cambios)"); continue
    a,b,_ = d.split('\t',2)
    # que lineas se borraron EXACTAMENTE
    dif = subprocess.run(["git","-C",RAIZ,"diff","--unified=0","HEAD","--",f],
                         capture_output=True, text=True).stdout
    borradas = [l[1:] for l in dif.splitlines()
                if l.startswith('-') and not l.startswith('---')]
    solo_frontmatter = all(l.startswith('updated: ') for l in borradas)
    res[f] = {"anadidas":int(a),"borradas":int(b),
              "lineas_borradas": borradas,
              "solo_es_la_fecha_del_frontmatter": solo_frontmatter}
    if not solo_frontmatter:
        mal.append(f+" (borra CONTENIDO: %s)" % borradas[:3])
    if len(borradas) > 1:
        mal.append(f+" (%d lineas borradas, se esperaba como mucho 1)" % len(borradas))
# control en los dos sentidos: el operador debe DETECTAR un borrado si lo hubiera
ctrl = subprocess.run(["git","-C",RAIZ,"diff","--numstat","HEAD~1","HEAD"],
                      capture_output=True, text=True).stdout.strip()
# control NEGATIVO del criterio: una linea que NO es frontmatter no debe pasar el filtro
ctrl_neg = all(l.startswith('updated: ') for l in ["## Patron 219 -- una cabecera real"])
ctrl_pos = all(l.startswith('updated: ') for l in ["updated: 2026-12-29"])
out = {"CERO_RED": True,
       "por_fichero": res,
       "total_anadidas": sum(v["anadidas"] for v in res.values()),
       "TOTAL_BORRADAS": sum(v["borradas"] for v in res.values()),
       "BORRADAS_QUE_SON_CONTENIDO": sum(
           0 if v.get("solo_es_la_fecha_del_frontmatter") else v["borradas"]
           for v in res.values()),
       "criterio": ("la unica linea borrada por fichero puede ser `updated:` del "
                    "frontmatter, que esta pasada esta OBLIGADA a cambiar (120-D6)"),
       "PUERTA": "ABIERTA" if not mal else "CERRADA",
       "incidencias": mal,
       "control_el_operador_ve_el_commit_del_sello": bool(ctrl),
       "control_positivo_frontmatter_pasa_espera_True": ctrl_pos,
       "control_negativo_cabecera_real_NO_pasa_espera_False": ctrl_neg}
print(json.dumps(out, ensure_ascii=False, indent=1))
sys.exit(0 if not mal else 1)
