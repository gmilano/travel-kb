#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Censo de celdas de los 8 repositorios con fichero de recorte -- pasada 140. CERO RED.

Nomination 1 de la 140 pide "cuantas celdas de las tablas ENTREGABLES cambian de VEREDICTO
(no de texto), con fichero y linea cada una". Para predecir eso hay que contar PRIMERO cuantas
celdas hay y que dice hoy cada una.

`Patron 283`: solo lineas que empiezan por `|` cuentan como celda. La prosa NO es una celda.
`139-D3`: un bar numerico sobre una poblacion que nadie conto mide la poblacion.
"""
import re, json, sys

OCHO = ["MRJonam91/OpenBureaucracy", "MRJonam91/eu261-claim", "MikkoParkkola/trvl",
        "aks129/HealthClawGuardrails", "alexgoldhoorn/legal-eta",
        "ivannikolovbg/repull-channel-manager", "medusajs/medusa",
        "sensepraxis/fangmanle-ai-native-pms"]

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
TODOS = DELIV + ["agents/trending.md", "repos/trending.md",
                 "intel/market.md", "intel/trends.md", "compose/patterns.md"]

# Veredicto = la familia/etiqueta de licencia que la celda publica. Se extrae de la propia fila.
FAM = re.compile(r'\b(AGPL-3\.0|GPL-3\.0|LGPL-3\.0|Apache-2\.0|MIT|MPL-2\.0|BSD-3-Clause|'
                 r'BSD-2-Clause|OSL-3\.0|AFL-3\.0|BUSL-1\.1|BUSL|Elastic-2\.0|EPL-2\.0|'
                 r'ODbL-1\.0|ISC|CC-BY-SA|EULA|propietari[ao]|sin concesi[oó]n|NO USAR|'
                 r'OTRA|no le[ií]do)\b', re.I)

def main():
    out = {}
    for slug in OCHO:
        out[slug] = {"celdas_entregables": [], "celdas_otras": [], "prosa": 0}
    for f in TODOS:
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            es_celda = line.lstrip().startswith("|")
            for slug in OCHO:
                if f"github.com/{slug}" not in line:
                    continue
                if not es_celda:
                    out[slug]["prosa"] += 1
                    continue
                reg = {"ref": f"{f}:{i}",
                       "familias_en_la_fila": sorted(set(m.group(0) for m in FAM.finditer(line))),
                       "fila": line.strip()[:300]}
                key = "celdas_entregables" if f in DELIV else "celdas_otras"
                out[slug][key].append(reg)
    tot_d = sum(len(v["celdas_entregables"]) for v in out.values())
    tot_o = sum(len(v["celdas_otras"]) for v in out.values())
    print(f"=== CENSO DE CELDAS DE LOS 8 (pasada 140, cero red) ===")
    for slug in OCHO:
        v = out[slug]
        print(f"{slug:42s} entregables={len(v['celdas_entregables']):3d} "
              f"otras={len(v['celdas_otras']):3d} prosa={v['prosa']:3d}")
    print(f"{'TOTAL':42s} entregables={tot_d:3d} otras={tot_o:3d}")
    json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
