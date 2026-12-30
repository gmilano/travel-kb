#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- la comprobacion que `136-P1` no hizo: v6 vs v8 vs v9 sobre CONCEDE,
los 419 cuerpos, campo por campo.

Criterio de aceptacion de v9 (el que la bar de la 136 debio tener):
  (a) **0 regresiones frente a v6** en `CONCEDE` -- ningun cuerpo que v6 acreditaba deja
      de acreditarse.
  (b) **las 10 ganancias de v8 se conservan** -- las licencias source-available siguen
      concediendo con su familia nombrada.
  (c) los controles de v9 sobre **cuerpos reales** pasan, con >= 1 positivo (`89-D2`).
"""
import os, sys, json, glob, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lector_concesion_v6 as V6
import lector_concesion_v8 as V8
import lector_concesion_v9 as V9
from pasada137_mencion import parte

assert V9.autotest(verboso=False), "los controles de v9 NO pasan: no se mide nada"

filas = []
for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        if not os.path.isfile(p):
            continue
        txt = open(p, encoding="utf-8", errors="replace").read()
        k, rama, tipo, conv = parte(f)
        a8, a9 = V8.analiza(txt), V9.analiza(txt)
        filas.append({"fichero": f, "clave_repo": k, "tipo": tipo,
                      "familia": a9["familia_NOMBRADA"], "via": a9["via_familia"],
                      "v6": bool(V6.concede(txt)[0]),
                      "v8": bool(a8["CONCEDE"]), "v9": bool(a9["CONCEDE"]),
                      "verbos_v9": a9["verbos"]})

reg_v6 = [x for x in filas if x["v6"] and not x["v9"]]       # (a)
gan_v6 = [x for x in filas if not x["v6"] and x["v9"]]
reg_v8 = [x for x in filas if x["v8"] and not x["v9"]]
gan8   = [x for x in filas if not x["v6"] and x["v8"]]        # las ganancias de v8
gan8_conservadas = [x for x in gan8 if x["v9"]]               # (b)
recuperados_v8 = [x for x in filas if x["v6"] and not x["v8"] and x["v9"]]

out = {"instrumento": "v9", "n_cuerpos": len(filas),
  "a_REGRESIONES_frente_a_v6": len(reg_v6),
  "detalle_regresiones_v6": reg_v6,
  "b_ganancias_de_v8": len(gan8), "b_ganancias_CONSERVADAS": len(gan8_conservadas),
  "b_cumplida": len(gan8) == len(gan8_conservadas),
  "regresiones_frente_a_v8": len(reg_v8), "detalle_reg_v8": reg_v8,
  "RECUPERADOS_que_v8_habia_perdido": [
      {"clave_repo": x["clave_repo"], "tipo": x["tipo"], "familia": x["familia"],
       "verbos_v9": x["verbos_v9"]} for x in recuperados_v8],
  "n_recuperados": len(recuperados_v8),
  "ganancias_netas_frente_a_v6": len(gan_v6),
  "familias_de_las_ganancias": dict(collections.Counter(
      x["familia"] for x in gan_v6).most_common()),
  "ACEPTACION": None}
out["ACEPTACION"] = (out["a_REGRESIONES_frente_a_v6"] == 0 and out["b_cumplida"])
with open(os.path.join(AQUI, "pasada137_v9_regresion.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

print("cuerpos:", len(filas))
print("(a) REGRESIONES de v9 frente a v6 :", len(reg_v6), "   (criterio: 0)")
for x in reg_v6:
    print("     🔴", x["clave_repo"], x["tipo"], x["familia"])
print("(b) ganancias de v8:", len(gan8), "-> conservadas por v9:", len(gan8_conservadas),
      "  (criterio: iguales)")
print("    familias:", dict(collections.Counter(x["familia"] for x in gan8).most_common()))
print("\nRECUPERADOS que v8 habia perdido:", len(recuperados_v8))
for x in recuperados_v8:
    print("     ·", x["clave_repo"], x["tipo"], x["familia"], "->", x["verbos_v9"])
print("\nganancia NETA de v9 frente a v6:", len(gan_v6))
print("familias de la ganancia neta:", out["familias_de_las_ganancias"])
print("\nACEPTACION de v9:", "PASA" if out["ACEPTACION"] else "🔴 NO PASA")
