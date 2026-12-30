#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 (`travel`) -- `137-P2`: EL ALCANCE, barrido a proposito. CERO RED.

Nominacion 2 de la 136. Pregunta: cuantos repositorios de esta KB tienen MAS DE UNA
LICENCIA SEGUN LA PARTE (por ruta, por directorio, por tipo REUSE, o dual).

Prediccion sellada ANTES de contar: barrido mecanico entre **30 y 95** cuerpos con
>= 1 marca, y de los aciertos en ficheros DE CONCESION **>= 1 de cada 3 es FALSO
POSITIVO**.

Controles positivos declarados en el sobre (ya me constan, NO cuentan como hallazgo):
`headwaymaps/headway` (alcance por ruta), `transitous` (codigo vs datos),
`open-mercato` (modulos enterprise).
"""
import os, sys, re, json, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lector_concesion_v8 as V8
from pasada137_mencion import parte, NO_CONCESION   # un solo parser, `obligacion 127`

MARCAS = [
  ("SPDX-FileCopyrightText", re.compile(r'SPDX-FileCopyrightText', re.I)),
  ("LICENSES/",              re.compile(r'\bLICENSES/')),
  ("REUSE",                  re.compile(r'\bREUSE(\.toml|\.software|\s+Specification)?\b')),
  ("clients/",               re.compile(r'\bclients/')),
  (".ee.",                   re.compile(r'\.ee\.|/ee/|\bee/\b')),
  ("portions of ... software", re.compile(r'portions of (this|the)\s+(software|code|work)', re.I)),
  ("with the exception of",  re.compile(r'with the exception of', re.I)),
  ("except for the",         re.compile(r'except for the\b', re.I)),
  ("the following dirs/files", re.compile(r'the following (directories|files|subdirectories|folders)', re.I)),
  ("dual-licensed",          re.compile(r'dual[\s\-]licen[cs]ed', re.I)),
  ("licensed under both",    re.compile(r'licen[cs]ed under both', re.I)),
]

DIRS = sorted(d for d in os.listdir(AQUI)
              if d.endswith("_cuerpos") and os.path.isdir(os.path.join(AQUI, d)))

filas, vistos = [], set()
for d in DIRS:
    for f in sorted(os.listdir(os.path.join(AQUI, d))):
        p = os.path.join(AQUI, d, f)
        if not os.path.isfile(p) or f in vistos:
            continue
        vistos.add(f)
        txt = open(p, encoding="utf-8", errors="replace").read()
        clave, rama, tipo, conv = parte(f)
        hits = []
        for nom, pat in MARCAS:
            m = pat.search(txt)
            if m:
                i = max(0, m.start() - 90)
                hits.append({"marca": nom,
                             "bytes_citados": txt[i:m.end() + 110].replace("\n", " ⏎ ")})
        if hits:
            filas.append({"fichero": f, "dir": d, "clave_repo": clave, "tipo": tipo,
                          "convenio": conv,
                          "es_concesion": (tipo not in NO_CONCESION) if tipo else None,
                          "n_marcas": len(hits), "marcas": [h["marca"] for h in hits],
                          "hits": hits})

por_marca = collections.Counter(m for f in filas for m in f["marcas"])
en_concesion = [f for f in filas if f["es_concesion"]]
en_readme = [f for f in filas if f["es_concesion"] is False]

out = {"cota": "137-P2",
       "n_cuerpos_barridos": len(vistos),
       "n_cuerpos_con_marca": len(filas),
       "prediccion_sellada_rango_[30,95]": 30 <= len(filas) <= 95,
       "por_marca": dict(por_marca.most_common()),
       "n_aciertos_en_fichero_de_concesion": len(en_concesion),
       "n_aciertos_en_README_o_aviso": len(en_readme),
       "repos_distintos_con_marca": len({f["clave_repo"] for f in filas}),
       "filas": filas}
with open(os.path.join(AQUI, "pasada137_alcance.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

print("cuerpos barridos:", len(vistos), "| con >=1 marca:", len(filas),
      "| prediccion [30,95] DENTRO:", out["prediccion_sellada_rango_[30,95]"])
print("repos distintos con marca:", out["repos_distintos_con_marca"])
print("por marca:", json.dumps(dict(por_marca.most_common()), ensure_ascii=False))
print("aciertos en fichero DE CONCESION:", len(en_concesion), "| en README/aviso:", len(en_readme))
print("\n--- LOS ACIERTOS EN FICHERO DE CONCESION (se leen TODOS a mano) ---")
for f in sorted(en_concesion, key=lambda x: str(x["clave_repo"])):
    print(f"\n### {f['clave_repo']}  [{f['tipo']}]  marcas={f['marcas']}")
    for h in f["hits"]:
        print(f"    · {h['marca']}: …{h['bytes_citados'][:200]}…")
