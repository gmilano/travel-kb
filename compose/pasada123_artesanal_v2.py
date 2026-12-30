#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""123-P3 v2 (travel). CORRIGE 123-D1.

v1 decidia "artesanal" leyendo la PRIMERA LINEA NO VACIA. Cuatro de sus cinco
positivos eran FALSOS: la PolyForm Noncommercial 1.0.0 trae una clausula
"Required Notice" que el autor puede IZAR por encima del titulo, y entonces la
primera linea es un copyright y no el nombre de la familia.

Regla v2, declarada: una concesion es ARTESANAL si NINGUNA linea del cuerpo ES
la linea de titulo de una familia conocida. Se busca el titulo EN TODO EL CUERPO,
no en la primera linea. Ademas se marca APARTE la auto-declaracion de licencia
propia ("This is a custom license", "All rights reserved except as granted below").

Es la MISMA leccion que 122-M2 le saco a `familia()`: parar de leer demasiado
pronto produce un veredicto con forma de dato.
"""
import json, re, urllib.request

PREV = json.load(open("compose/pasada123_artesanal.json", encoding="utf-8"))

TITULOS = [
 ("MIT", r'^#?\s*MIT Licen[cs]e\s*$'), ("Apache-2.0", r'^\s*Apache Licen[cs]e\s*$'),
 ("BSD", r'^\s*BSD\s+[23]'), ("GPL-3.0", r'GNU GENERAL PUBLIC LICENSE'),
 ("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC LICENSE'), ("LGPL", r'GNU LESSER GENERAL PUBLIC'),
 ("MPL-2.0", r'Mozilla Public Licen[cs]e Version 2\.0'), ("ISC", r'^#?\s*ISC Licen[cs]e'),
 ("EPL", r'Eclipse Public Licen[cs]e'), ("OSL", r'Open Software Licen[cs]e'),
 ("AFL", r'Academic Free Licen[cs]e'), ("EUPL", r'EUROPEAN UNION PUBLIC LICEN[CS]E'),
 ("Unlicense", r'^\s*This is free and unencumbered'), ("CC", r'Creative Commons Attribution'),
 ("Elastic", r'^#?\s*Elastic Licen[cs]e 2\.0\s*$'), ("BSL", r'Business Source Licen[cs]e'),
 ("SSPL", r'Server Side Public Licen[cs]e'),
 ("PolyForm", r'^#?\s*PolyForm \w+ Licen[cs]e \d'),
]
PROPIA = [r'This is a custom licen[cs]e', r'All rights reserved except as granted below',
          r'Source-Available Licen[cs]e']

def leer(slug, br, g):
    try:
        with urllib.request.urlopen("https://raw.githubusercontent.com/%s/%s/%s"%(slug,br,g),
                                    timeout=45) as f:
            return f.read().decode("utf-8","replace")
    except Exception:
        return None

res, art, fam_ok, propia = {}, [], [], []
for s, v in PREV["detalle"].items():
    if not v.get("fichero"): continue
    cuerpo = leer(s, v["rama"], v["fichero"])
    if cuerpo is None: res[s] = {"estado":"RELECTURA_FALLO"}; continue
    lineas = cuerpo.split("\n")
    hallado = []
    for n, p in TITULOS:
        for i, l in enumerate(lineas):
            if re.search(p, l.strip(), re.I):
                hallado.append({"familia": n, "linea": i+1, "texto": l.strip()[:90]}); break
    es_propia = [p for p in PROPIA if re.search(p, cuerpo[:1200], re.I)]
    es_art = (len(hallado) == 0)
    if es_art: art.append(s)
    else: fam_ok.append(s)
    if es_propia: propia.append(s)
    res[s] = {"rama": v["rama"], "fichero": v["fichero"], "bytes": len(cuerpo),
              "primera_linea": next((l.strip() for l in lineas if l.strip()), "")[:100],
              "titulos_de_familia_HALLADOS": hallado,
              "autodeclara_licencia_PROPIA": es_propia,
              "ARTESANAL_v2": es_art,
              "v1_dijo_ARTESANAL": bool(v.get("ARTESANAL"))}

falsos_pos = [s for s, r in res.items()
              if r.get("v1_dijo_ARTESANAL") and not r.get("ARTESANAL_v2")]

sal = {"instrumento":"123-P3 v2 -- corrige 123-D1 (test de linea de titulo)",
 "regla_v2":"artesanal = ninguna linea del CUERPO es titulo de familia conocida",
 "denominador": len(res),
 "n_ARTESANAL_v2": len(art), "ARTESANAL_v2": art,
 "n_con_familia_reconocible": len(fam_ok),
 "n_autodeclara_PROPIA": len(propia), "autodeclara_PROPIA": propia,
 "bar": 3, "veredicto": "ACIERTO" if len(art) >= 3 else "REFUTADA",
 "v1_n_ARTESANAL": PREV["n_ARTESANAL"], "v1_veredicto": PREV["veredicto"],
 "FALSOS_POSITIVOS_de_v1": falsos_pos, "n_FALSOS_POSITIVOS": len(falsos_pos),
 "detalle": res}
print(json.dumps(sal, ensure_ascii=False, indent=1))
