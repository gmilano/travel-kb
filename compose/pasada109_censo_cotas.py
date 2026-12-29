#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`109-P2` (censo de cotas, obligacion 136 medida sobre si misma) y `109-P6` (denominadores
heredados re-derivados). CERO RED.
"""
import json, os, re, sys, glob
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)

# ================= `109-P2`: censo de las cotas selladas en las 100-108 ================
sobres = sorted(glob.glob("compose/predictions_pasada1[0-9][0-9].md"))
sobres = [s for s in sobres if re.search(r'pasada1(0[0-8])\.md$', s)]
print(f"=== SOBRES barridos: {len(sobres)} -> {[os.path.basename(s) for s in sobres]}")

RX_ID = re.compile(r'`?(1[0-9][0-9]-P[0-9][a-z]?)`?')
RX_TASA = re.compile(r'0,\d{2}|\b\d{1,3}\s?%|\bfraccion\b|\bfracci[óo]n\b|\btasa\b', re.I)
# Propiedad DE FILA: la cota habla de filas/celdas/repos/ficheros de un corpus contado.
RX_FILA = re.compile(r'\bfilas?\b|\bceldas?\b|\brepositorios?\b|\bficheros?\b|\bslugs?\b|'
                     r'\bentradas?\b|\bconcesion|\bde (los|las) \d', re.I)

ids = {}
for sp in sobres:
    pas = re.search(r'pasada(1\d\d)\.md$', sp).group(1)
    for linea in open(sp, encoding="utf-8").read().split("\n"):
        for m in RX_ID.finditer(linea):
            i = m.group(1)
            if not i.startswith(pas): continue      # ids de OTRAS pasadas citados de refilon
            r = ids.setdefault(i, {"pasada": pas, "lineas": []})
            if len(linea.strip()) > 25: r["lineas"].append(linea.strip())

for i, r in ids.items():
    txt = " ".join(r["lineas"])
    r["es_tasa"] = bool(RX_TASA.search(txt))
    r["es_fila"] = bool(RX_FILA.search(txt))
n = len(ids)
tasa = [i for i, r in ids.items() if r["es_tasa"]]
fila = [i for i in tasa if ids[i]["es_fila"]]
print(f"\n=== `109-P2a` ids `1NN-P*` sellados en las 100-108: {n}")
print(f"    los que expresan su cota como TASA: {len(tasa)}/{n} = {len(tasa)/n:.4f}")
print(f"    bar sellado: >= 0,40  =>  {'✅ ACIERTO' if len(tasa)/n >= 0.40 else '🔴 REFUTADA'}")
print(f"\n=== `109-P2b` de esos, los que acotan una propiedad DE FILA (caen bajo la 136): {len(fila)}")
print(f"    bar sellado: >= 8  =>  {'✅ ACIERTO' if len(fila) >= 8 else '🔴 REFUTADA'}")
print(f"    {sorted(fila)}")
por_pasada = {}
for i in fila: por_pasada.setdefault(ids[i]["pasada"], []).append(i)
print(f"\n    repartidos por pasada: "
      f"{ {k: len(v) for k, v in sorted(por_pasada.items())} }")
print(f"    🔑 La obligacion 136 no nace de un caso: nace de {len(fila)} cotas ya selladas")
print(f"       que la habrian necesitado, repartidas por {len(por_pasada)} pasadas.")

# ================= `109-P6`: denominadores heredados, RE-DERIVADOS =====================
print(f"\n\n=== `109-P6` DENOMINADORES HEREDADOS, re-derivados con su FILTRO y no con su NOMBRE")
adm = json.load(open("compose/pasada109_admision_v2.json", encoding="utf-8"))
rd = adm["denominadores_rederivados"]

# el cuarto: 1.710 celdas con bytes Y familia -- se re-deriva con el MISMO filtro de la 108
sys.path.insert(0, os.path.join(RAIZ, "compose"))
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
SEP = r'\.\u00a0 '
RX_BYTES = re.compile(r'(\d{1,3}(?:[' + SEP + r']\d{3})+|\d{3,6})\s*B\b')
FAM = {"GPL-3.0": [r'(?<![A-Z])GPL[\s\-]?3\.0'], "AGPL-3.0": [r'AGPL[\s\-]?3\.0'],
       "LGPL-3.0": [r'LGPL[\s\-]?3\.0'], "GPL-2.0": [r'(?<![A-Z])GPL[\s\-]?2\.0'],
       "MIT": [r'\bMIT\b'], "Apache-2.0": [r'Apache[\s\-]?2\.0'],
       "BSD-3-Clause": [r'BSD[\s\-]?3'], "MPL-2.0": [r'MPL[\s\-]?2\.0'],
       "OSL-3.0": [r'OSL[\s\-]?3\.0'], "CC-BY": [r'CC[\s\-]?BY'], "ODbL": [r'ODbL'],
       "CC0": [r'CC0'], "EUPL": [r'EUPL'], "ISC": [r'\bISC\b'], "AFL-3.0": [r'AFL[\s\-]?3\.0']}
def familias_en(c):
    out = [f for f, p in FAM.items() if any(re.search(x, c, re.I) for x in p)]
    if "AGPL-3.0" in out and "GPL-3.0" in out and not re.search(r'(?<![A-Z])GPL[\s\-]?3\.0', c):
        out.remove("GPL-3.0")
    return out
n_cf, n_peq = 0, 0
for f in CONTENIDO:
    for l in open(f, encoding="utf-8").read().split("\n"):
        if not l.strip().startswith("|"): continue
        for celda in [c.strip() for c in l.strip().strip("|").split("|")]:
            mb = RX_BYTES.search(celda)
            if not mb or not familias_en(celda): continue
            n_cf += 1
            if int(re.sub(r'[\.\u00a0 ]', '', mb.group(1))) < 500: n_peq += 1

TABLA = [("oro ciego de la 108", 58, rd["oro"]),
         ("positivos de oro", 55, rd["positivos"]),
         ("negativos de oro", 3, rd["negativos"]),
         ("lote de las seis agujas", 98, rd["lote_agujas"]),
         ("celdas con bytes Y familia", 1710, n_cf),
         ("celdas < 500 B", 12, n_peq)]
print(f"    {'denominador':<30} {'sellado':>8} {'re-derivado':>12}  veredicto")
difieren = 0
for nom, sell, red in TABLA:
    ok = (sell == red); difieren += (not ok)
    print(f"    {nom:<30} {sell:>8} {red:>12}  {'✅ cuadra' if ok else '🔴 DIFIERE'}")
# 🔴 `109-D2`, defecto de ESTE instrumento, corregido antes de puntuar: la primera version
# evaluo `TABLA[:4]` -- (oro, positivos, negativos, lote) -- cuando LOS CUATRO QUE EL SOBRE
# SELLA son (58, 98, 12, 1.710). El corte por POSICION no es el corte por NOMBRE, y habria
# publicado ACIERTO donde hay REFUTADA. Se nombran los cuatro, no se cuentan por indice.
LOS_CUATRO = {"oro ciego de la 108", "lote de las seis agujas",
              "celdas < 500 B", "celdas con bytes Y familia"}
print(f"\n    `109-P6` bar sellado: EXACTAMENTE 0 de los 4 heredados difieren")
print(f"    los CUATRO que el sobre nombra: {sorted(LOS_CUATRO)}")
d4 = sum(1 for nom, s, r in TABLA if nom in LOS_CUATRO and s != r)
print(f"    de los CUATRO sellados (58, 98, 12, 1.710) difieren: {d4}")
print(f"    => {'✅ ACIERTO' if d4 == 0 else '🔴 REFUTADA'}")
print(f"    🔑 Tasa base 1,0000 (la 108 re-derivo 1 de 1 y difirio): la cota iba CONTRA el precedente.")

json.dump({"109-P2a": {"ids_totales": n, "ids_tasa": len(tasa), "fraccion": len(tasa)/n,
                       "bar": 0.40, "veredicto": "ACIERTO" if len(tasa)/n >= 0.40 else "REFUTADA"},
           "109-P2b": {"ids_fila": len(fila), "lista": sorted(fila), "bar": 8,
                       "por_pasada": {k: sorted(v) for k, v in sorted(por_pasada.items())},
                       "veredicto": "ACIERTO" if len(fila) >= 8 else "REFUTADA"},
           "109-P6": {"tabla": [{"denominador": a, "sellado": b, "rederivado": c,
                                 "cuadra": b == c} for a, b, c in TABLA],
                      "difieren_de_los_cuatro": d4, "bar": 0, "tasa_base": 1.0,
                      "veredicto": "ACIERTO" if d4 == 0 else "REFUTADA"},
           "ids_censados": {i: {"pasada": r["pasada"], "es_tasa": r["es_tasa"],
                                "es_fila": r["es_fila"]} for i, r in sorted(ids.items())}},
          open("compose/pasada109_censo_cotas.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada109_censo_cotas.json")
