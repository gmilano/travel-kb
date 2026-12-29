#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Estrato railML -- pasada 116 (travel).

La aguja `railML` devolvio 30 FUERTES de 30 devueltos sobre un total_count de 46:
el estrato entero del formato de intercambio ferroviario europeo, que esta KB no
habia publicado en 115 pasadas.

Se lee la concesion DEL FICHERO en 52 rutas + DESCRIPTION (canal 5, 116-D3).
Nada se publica sin: ls-remote OK + concesion leida o ausencia medida en 52+ rutas.
"""
import json, subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lector_concesion_mod import leer

SLUGS = [
 "finnishtransportagency/infra2railml",
 "pedrordgs/RailML-Utilities",
 "SebAlbert/osm2railML",
 "tomjamesis/RailML",
 "Matdata-eu/raillML-to-ERA",
 "sesam-community/railml-elements",
 "keepsky/Railml_simulator",
 "keepsky/Railml_editor",
 "stefan-panescu/py-qt-railml-cad",
 "atilli/RailMLViewer",
 "trafikverket/railML-implementation-ertms-interlocking",
 "trafikverket/railML-docs",
 "fuzzysolutions/RailQGIS",
 "simulate-digital-rail/railml-exporter",
 "Moritz-Schmidt/dtakt-railml2netzgrafik",
 "crahmig/railML3",
]

def existe(slug):
    r = subprocess.run(["git","ls-remote",f"https://github.com/{slug}","HEAD"],
                       capture_output=True, text=True, timeout=40)
    return r.returncode == 0

def api(slug):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "--jq",".items[0] | {s:.stargazers_count,p:.pushed_at,l:.license.spdx_id,g:.language,d:.description}"],
                       capture_output=True, text=True, timeout=60)
    try: return json.loads(r.stdout) if r.stdout.strip() else {}
    except Exception: return {}

filas = []
for s in SLUGS:
    ex = existe(s)
    a = api(s) if ex else {}
    h = leer(s) if ex else []
    fams = sorted({x["familia"] for x in h if x["familia"]})
    filas.append({
      "slug": s, "existe": ex,
      "stars": a.get("s"), "pushed": a.get("p"), "lang": a.get("g"),
      "lic_API": a.get("l"), "desc": (a.get("d") or "")[:110],
      "n_ficheros": len(h),
      "rutas": [{"ruta":x["ruta"],"bytes":x["bytes"],"familia":x["familia"]} for x in h[:3]],
      "familias_LEIDAS": fams,
      "sin_concesion_en_52_rutas": ex and len(h)==0,
      "DISCREPA_API_vs_FICHERO": bool(fams) and a.get("l") not in (None,"NOASSERTION") and a.get("l") not in fams,
    })

perm = {"MIT","Apache-2.0","ISC","BSD-3","BSD-2"}
res = {"filas": filas, "resumen": {
  "sondeados": len(filas),
  "existen": sum(1 for f in filas if f["existe"]),
  "con_concesion_LEIDA": sum(1 for f in filas if f["familias_LEIDAS"]),
  "PERMISIVOS": sum(1 for f in filas if perm & set(f["familias_LEIDAS"])),
  "copyleft_o_EUPL": sum(1 for f in filas if set(f["familias_LEIDAS"]) - perm),
  "SIN_concesion_en_52_rutas": sum(1 for f in filas if f["sin_concesion_en_52_rutas"]),
  "discrepancias_API_vs_fichero": [f["slug"] for f in filas if f["DISCREPA_API_vs_FICHERO"]],
}}
print(json.dumps(res, ensure_ascii=False, indent=1))
