#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 129 (travel) -- `129-M1`: CENSO PRECONDICION, antes del sobre sellado.

La nominacion 1 de la 128 ordena: «sellese el bar tras contar cuantas celdas
existen, no antes». Esto cuenta. NO juzga lo que dicen: eso es el bar.

Entrada: `pasada128_v4_diff.json` -> las 21 filas cuya concesion `v3` leyo mal.
Salida: por slug, en que ficheros de contenido aparece, en cuantas FILAS DE TABLA,
y cual es el texto de la celda de licencia de cada una.
Cero red.
"""
import os, json, re

R  = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(R)
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

d = json.load(open(os.path.join(R, "pasada128_v4_diff.json"), encoding="utf-8"))
SLUGS = [r["slug"] for r in d["arregladas"]]
assert len(SLUGS) == 21, len(SLUGS)

# cache de lineas por fichero
LIN = {}
for f in FICHEROS:
    LIN[f] = open(os.path.join(KB, f), encoding="utf-8").read().splitlines()

# tokens de licencia que esta KB usa en sus celdas
TOK = re.compile(r'\b(CC0(?:-1\.0)?|CC[- ]BY(?:-SA)?(?:-4\.0)?|MIT|ISC|Apache-?2\.0|'
                 r'BSD-[23]-Clause|BSD|MPL-?2\.0|GPL-?[23]\.0|AGPL-?3\.0|LGPL-?[23]\.1?|'
                 r'ODbL(?:-1\.0)?|OSL-3\.0|AFL-3\.0|EUPL(?:-1\.2)?|Unlicense|'
                 r'NOASSERTION|SIN CONCESI[OÓ]N|sin concesi[oó]n|NO_CONCESION|'
                 r'sin fichero|UNKNOWN|propietari[ao]|PROPIETARIO)\b', re.I)

informe = {"slugs": {}, "resumen": {}}
n_con_fila = n_sin_fila = 0
total_filas = total_celdas_lic = 0

for slug in SLUGS:
    ent = {"filas": [], "menciones_no_tabla": 0}
    for f in FICHEROS:
        for i, l in enumerate(LIN[f], 1):
            if slug not in l:
                continue
            if not l.lstrip().startswith("|"):
                ent["menciones_no_tabla"] += 1
                continue
            celdas = [c.strip() for c in l.strip().strip("|").split("|")]
            # celda de licencia = la primera celda con un token de licencia
            # QUE NO sea la celda donde vive el enlace al propio repo
            cel_lic, idx_lic = None, None
            for j, c in enumerate(celdas):
                if slug in c:
                    continue
                if TOK.search(c):
                    cel_lic, idx_lic = c, j
                    break
            ent["filas"].append({
                "fichero": f, "linea": i, "n_celdas": len(celdas),
                "celda_licencia": cel_lic, "idx": idx_lic,
                "fila": l.strip()[:400]})
    informe["slugs"][slug] = ent
    if ent["filas"]:
        n_con_fila += 1
        total_filas += len(ent["filas"])
        total_celdas_lic += sum(1 for r in ent["filas"] if r["celda_licencia"])
    else:
        n_sin_fila += 1

informe["resumen"] = {
    "n_slugs": len(SLUGS),
    "slugs_con_al_menos_una_fila_de_tabla": n_con_fila,
    "slugs_SIN_NINGUNA_fila_de_tabla": n_sin_fila,
    "total_filas_de_tabla": total_filas,
    "total_filas_con_celda_de_licencia_detectada": total_celdas_lic,
    "total_filas_SIN_celda_de_licencia_detectada": total_filas - total_celdas_lic,
}
json.dump(informe, open(os.path.join(R, "pasada129_censo.json"), "w",
                        encoding="utf-8"), indent=1, ensure_ascii=False)

print("=== 129-M1  CENSO (precondicion, antes del sello) ===")
for k, v in informe["resumen"].items():
    print("  %-52s %s" % (k, v))
print()
for slug, ent in informe["slugs"].items():
    print("%-50s filas=%d  no_tabla=%d" % (slug, len(ent["filas"]), ent["menciones_no_tabla"]))
    for r in ent["filas"]:
        print("     %-24s:%-6d  celda_lic=%r" % (r["fichero"], r["linea"], r["celda_licencia"]))
