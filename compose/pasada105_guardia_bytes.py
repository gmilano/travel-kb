#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`105-P2b` -- pasada 105 (travel). QUE ES, DE VERDAD, LO QUE LA GUARDIA MARCA.

🔴 LA UNIDAD. `105-P2a` midio 65 FILAS marcadas que son solo 28 FICHEROS DISTINTOS por
   huella. La nominacion pregunta por CONCESIONES, no por filas => se publican LAS DOS
   unidades con su suma (obligacion 118). Es la familia de `89-D4` de retail (un recuento
   de contenido duplicado leido como doble conteo) y aqui va en direccion CONTRARIA: la
   misma concesion citada en varias filas NO son varias concesiones.

🔴 `105-M2`: `valhalla/valhalla` (puntero de 44 B) NO SALE MARCADO, y no por un fallo del
   extractor: la guardia solo mira familias PERMISIVAS y un PUNTERO NO TIENE FAMILIA.
   La clase que la guardia no puede ver se nombra aqui.
"""
import re, json, os, subprocess, collections, hashlib
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(RAIZ)
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
PERMISIVAS = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense",
              "MIT (zh)","Apache-2.0 (zh)","BSD-3","BSD-2"}
d = json.load(open("compose/pasada105_guardia_corpus.json", encoding="utf-8"))
marcadas = d["105-P2a"]["detalle"]

# ---- 1. LA UNIDAD: filas vs ficheros distintos --------------------------------
por_huella = collections.defaultdict(lambda: {"filas": 0, "slugs": set(), "bytes": None, "familia": None})
for x in marcadas:
    e = por_huella[x["huella"]]; e["filas"] += 1; e["bytes"] = x["bytes"]; e["familia"] = x["familia"]
    if x.get("slug"): e["slugs"].add(x["slug"])
# denominador en FICHEROS: huellas distintas de todo el estrato permisivo publicado
# 🔴 `105-D2`, MI DEFECTO: este regex era r'([\d.,]{2,9})\s*B\b' y NO admitia el
#    ESPACIO como separador de millares. El corpus usa DOS: `.` (2.915 veces) y ` ` (120).
#    `11 351 B` casaba como `351` => 65 filas inventadas por debajo de la guardia y una
#    REFUTACION que era mia, no de la KB. Censo de separadores antes de arreglar, no despues.
ANCHO_B = re.compile(r'(?<![\d.])(\d{1,3}(?:[. ]\d{3})+|\d+)\s*B\b'); ANCHO_H = re.compile(r'`([0-9a-f]{12})`')
FAM = re.compile(r'\b(MIT|Apache-2\.0|BSD-3-Clause|BSD-2-Clause|ISC|Unlicense|MPL-2\.0|'
                 r'GPL-3\.0|GPL-2\.0|AGPL-3\.0|LGPL(?:-3\.0|-2\.1)?|EUPL(?:-1\.2)?|CC0|'
                 r'CC-BY(?:-4\.0|-NC|-SA)?|OSL-3\.0|AFL-3\.0|PolyForm[\w ]*)\b')
perm_h = {}
for f in CONT:
    for linea in open(f, encoding="utf-8").read().splitlines():
        hs, bs, fams = ANCHO_H.findall(linea), ANCHO_B.findall(linea), FAM.findall(linea)
        if hs and bs and fams and fams[0] in PERMISIVAS:
            perm_h.setdefault(hs[0], int(bs[0].replace(".","").replace(",","").replace(" ","")))
n_fich = len(perm_h); n_marc = len(por_huella)
print("=== `105-P2b` -- LA UNIDAD PRIMERO (obligacion 118)")
print(f"    FILAS permisivas con huella .......... {d['105-P2a']['permisivas_ancho']}")
print(f"    FICHEROS DISTINTOS (por huella) ...... {n_fich}")
print(f"    FILAS marcadas por la guardia ........ {len(marcadas)}  ⇒ {len(marcadas)/d['105-P2a']['permisivas_ancho']:.4f}")
print(f"    FICHEROS DISTINTOS marcados .......... {n_marc}  ⇒ {n_marc/n_fich:.4f}")
print(f"    🔑 la razon filas/ficheros es {len(marcadas)/n_marc:.2f}: la MISMA concesion citada en varias filas")

# ---- 2. LEER LOS BYTES de los que se puede nombrar ----------------------------
import sys; sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada105_lector_extendido import lee
nombrables = {h: e for h, e in por_huella.items() if e["slugs"]}
print(f"\n=== de los {n_marc} ficheros marcados, con slug recuperable: {len(nombrables)}")
print(f"    🔴 los otros {n_marc-len(nombrables)} se publicaron SIN el slug en la misma linea:")
print(f"       no son inauditables, pero esta pasada NO los audita y lo dice (obligacion 82).")

CLASES = {"PARAMETROS": r'^\s*(YEAR|COPYRIGHT HOLDER|AUTHOR|FULLNAME|PROJECT)\s*[:=]',
          "PUNTERO":    r'\b(see|véase|vease|refer to|contained in|found in|is in)\b.{0,40}(COPYING|LICEN[SC]E)',
          "SOLO_TITULO": r'^\s*(MIT|BSD|Apache)[\w .\-]{0,30}(Licen[sc]e)?\s*$'}
res = []
for h, e in sorted(nombrables.items(), key=lambda kv: kv[1]["bytes"]):
    slug = sorted(e["slugs"])[0]
    r = lee(slug)
    txt = r.get("primeras") or ""
    clase = "CONCEDE" if r.get("bytes") and r["bytes"] >= 900 else None
    if r.get("concesion") == "SIN CONCESION LEGIBLE": clase = "NO_ALCANZABLE_HOY"
    if clase is None:
        clase = "SIN_PARRAFO_OPERATIVO"
        for nom, rx in CLASES.items():
            if re.search(rx, txt, re.I | re.M): clase = nom; break
        if re.search(r'Permission is hereby granted|Licensed under the Apache|'
                     r'Redistribution and use', txt, re.I): clase = "CONCEDE"
    coincide = (r.get("huella") == h)
    res.append({"huella_publicada": h, "bytes_publicados": e["bytes"], "slug": slug,
                "filas": e["filas"], "familia_publicada": e["familia"],
                "huella_hoy": r.get("huella"), "bytes_hoy": r.get("bytes"),
                "ruta_hoy": r.get("ruta"), "concesion_hoy": r.get("concesion"),
                "REPRODUCE": coincide, "clase": clase, "primeras": txt[:95]})
    print(f"\n    {'✅' if coincide else '🔴'} {slug}  publicado {e['bytes']} B `{h}` {e['familia']}")
    print(f"       hoy: {r.get('bytes')} B `{r.get('huella')}` {r.get('concesion')} via {r.get('ruta')}")
    print(f"       CLASE: {clase}")
    print(f"       :: {txt[:95]}")

c = collections.Counter(x["clase"] for x in res)
ausentes = sum(v for k, v in c.items() if k in ("SIN_PARRAFO_OPERATIVO","PARAMETROS","SOLO_TITULO"))
punteros = c.get("PUNTERO", 0)
print(f"\n=== CLASIFICACION de los {len(res)} auditados (obligacion 118)")
print(f"    {dict(c)}  suma={sum(c.values())}")
prec = ausentes/len(res) if res else 0.0
print(f"    realmente SIN PARRAFO QUE CONCEDA: {ausentes} de {len(res)} = {prec:.4f}")
print(f"    PUNTEROS (concede en otro fichero): {punteros}")
P2b = "ACIERTO" if prec < 1.0 else "REFUTADA"
print(f"    bar sellado: proporcion de ausencias REALES < 1,00  ⇒  `105-P2b` {P2b}")
no_rep = [x for x in res if not x["REPRODUCE"]]
print(f"\n🔴 FILAS QUE NO SE REPRODUCEN HOY: {len(no_rep)} de {len(res)}")
for x in no_rep: print(f"    {x['slug']}: publicado `{x['huella_publicada']}` vs hoy `{x['huella_hoy']}`")

json.dump({"unidad": {"filas_permisivas": d["105-P2a"]["permisivas_ancho"], "ficheros_distintos": n_fich,
                      "filas_marcadas": len(marcadas), "ficheros_marcados": n_marc,
                      "proporcion_filas": round(len(marcadas)/d["105-P2a"]["permisivas_ancho"],4),
                      "proporcion_ficheros": round(n_marc/n_fich,4)},
           "105-P2b": {"bar": "< 1.00", "medido": round(prec,4), "estado": P2b,
                       "clases": dict(c), "auditados": len(res), "sin_slug": n_marc-len(nombrables)},
           "detalle": res},
          open("compose/pasada105_guardia_bytes.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_guardia_bytes.json")
