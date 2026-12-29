#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""116-P2 -- pasada 116 (travel). Nominacion 4 de la 115: LA FILA QUE LA API HARIA DESCARTAR.

Pregunta: sobre slugs cuyo license.spdx_id es NOASSERTION, que fraccion publica un
fichero de concesion que SI resuelve a familia PERMISIVA (MIT/Apache-2.0/BSD/ISC)?

Cota sellada: >= 40 %. Denominador puntuable minimo: 10. Si queda < 10 => NO PUNTUABLE.
116-P2a: la concesion se lee DEL FICHERO, con ruta y bytes publicados.
"""
import subprocess, json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CONSULTAS = ["gtfs","railml","airline","hotel booking","itinerary","transit feed",
             "flight search","airport","travel agency","netex","siri transit","aviation"]

def api(q, page=1):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","per_page=100","-f",f"page={page}"],
                       capture_output=True, text=True, timeout=90)
    if r.returncode != 0: return {"_error": r.stderr[:160]}
    try: return json.loads(r.stdout)
    except Exception as e: return {"_error": str(e)[:160]}

noass, vistos = [], set()
por_consulta = {}
for q in CONSULTAS:
    d = api(q)
    if "_error" in d:
        por_consulta[q] = {"error": d["_error"]}; continue
    n = 0
    for it in d.get("items", []):
        spdx = (it.get("license") or {}).get("spdx_id")
        full = it.get("full_name")
        if spdx == "NOASSERTION" and full and full not in vistos:
            vistos.add(full)
            noass.append({"slug": full, "stars": it.get("stargazers_count"),
                          "desc": (it.get("description") or "")[:90]})
            n += 1
    por_consulta[q] = {"devueltos": len(d.get("items", [])), "NOASSERTION_nuevos": n}

print(json.dumps({"fase1_recoleccion": por_consulta,
                  "NOASSERTION_distintos": len(noass)}, ensure_ascii=False, indent=1),
      file=sys.stderr)


from lector_concesion_mod import leer, FAMILIAS

PERMISIVAS = {"MIT","Apache-2.0","ISC","BSD-3","BSD-2","Unlicense"}

res = {"fase1_por_consulta": por_consulta, "NOASSERTION_distintos": len(noass), "filas": []}
permisivas = 0; con_fichero = 0
for r in noass[:34]:
    h = leer(r["slug"])
    fams = sorted({x["familia"] for x in h if x["familia"]})
    perm = bool(PERMISIVAS & set(fams))
    if h: con_fichero += 1
    if perm: permisivas += 1
    res["filas"].append({**r, "n_ficheros": len(h),
                         "rutas": [{"ruta": x["ruta"], "bytes": x["bytes"], "familia": x["familia"]} for x in h[:4]],
                         "familias": fams, "PERMISIVA": perm})

den = len(res["filas"])
res["resumen"] = {
 "denominador_sondeado": den,
 "con_al_menos_un_fichero": con_fichero,
 "resuelven_a_PERMISIVA": permisivas,
 "fraccion_permisiva": round(100.0*permisivas/den, 1) if den else None,
 "sin_fichero_en_52_rutas": den - con_fichero,
 "cota_sellada": ">= 40 %, denominador puntuable >= 10",
 "PUNTUABLE": den >= 10,
}
print(json.dumps(res, ensure_ascii=False, indent=1))
