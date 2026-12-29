#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""117-P2a -- CERO RED. De los 12 slugs no comerciales del corpus: ¿como estan escritos HOY?
La direccion del error que cuesta un entregable: «no comercial» es la respuesta OPUESTA a
«permisiva» y la 116 (116-D6) las encontro en el mismo cubo."""
import re, json, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
P2 = json.load(open(os.path.join(RAIZ,"compose/pasada117_p2_resultado.json"), encoding="utf-8"))
OBJETIVO = P2["UNION_de_slugs_no_comerciales_del_corpus"]
PERM = re.compile(r'\b(MIT|Apache-2\.0|BSD-[23]|ISC|Unlicense)\b')
NC   = re.compile(r'PolyForm|Prosperity|BUSL|Business Source|Elastic License|SSPL|Commons Clause|no comercial|[Nn]oncommercial')
DESC = re.compile(r'[Ss]in (?:ninguna )?concesi[oó]n|no resuelve a familia|SIN concesión|desconocid', re.I)

filas = {s: [] for s in OBJETIVO}
for f in FICHEROS:
    for i, l in enumerate(open(os.path.join(RAIZ,f),encoding="utf-8").read().splitlines(), 1):
        if not l.lstrip().startswith("|"): continue
        for s in OBJETIVO:
            if "github.com/"+s in l:
                filas[s].append({"fichero": f, "linea": i,
                                 "cita_permisiva": sorted(set(PERM.findall(l))),
                                 "cita_no_comercial": bool(NC.search(l)),
                                 "cita_ausencia": bool(DESC.search(l)),
                                 "extracto": l.strip()[:150]})
out, resumen = {}, {"CORRECTO_no_comercial":0, "ESCRITO_COMO_PERMISIVO":0,
                    "ESCRITO_COMO_AUSENCIA_O_DESCONOCIDO":0, "SIN_CLASIFICAR_EN_LA_FILA":0}
for s, fs in filas.items():
    nc  = any(x["cita_no_comercial"] for x in fs)
    per = any(x["cita_permisiva"] for x in fs)
    aus = any(x["cita_ausencia"] for x in fs)
    if nc: clase = "CORRECTO_no_comercial"
    elif per: clase = "ESCRITO_COMO_PERMISIVO"
    elif aus: clase = "ESCRITO_COMO_AUSENCIA_O_DESCONOCIDO"
    else: clase = "SIN_CLASIFICAR_EN_LA_FILA"
    resumen[clase] += 1
    out[s] = {"clase": clase, "n_filas": len(fs), "filas": fs}
json.dump({"resumen": resumen, "por_slug": out},
          open(os.path.join(RAIZ,"compose/pasada117_p2a_resultado.json"),"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(resumen, ensure_ascii=False, indent=1))
for s, v in out.items():
    print(f"\n{v['clase']:<36} {s}  ({v['n_filas']} filas)")
    for x in v["filas"][:2]:
        print(f"   {x['fichero']}:{x['linea']}  perm={x['cita_permisiva']} nc={x['cita_no_comercial']}")
        print(f"      {x['extracto'][:140]}")
