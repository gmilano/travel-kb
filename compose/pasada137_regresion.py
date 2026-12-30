#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-D4`: LA REGRESION QUE `136-P1` DECLARO INEXISTENTE.

🔴 `136-P1` sello «**0 regresiones** de familia sobre los cuerpos que hoy nombran una» y
se puntuo ACIERTO. La bar decia **de familia**. El arreglo no toco la familia: toco el
VERBO. Y el verbo decide `CONCEDE`, que es el campo del que depende si un estudio puede
facturar. **La bar midio el campo que el arreglo no cambiaba.**

El arreglo: el verbo `OSL/AFL: «Licensor (hereby )?grants You»` de v3/v4/v6 paso en v8 a
exigir `hereby` -- para que PolyForm/Elastic («the licensor grants you») dejasen de
acreditarse a OSL/AFL.

🔴 El texto REAL de OSL-3.0 que guarda este corpus dice «Licensor grants You a worldwide,
royalty-free» -- **SIN `hereby`**. La fixture `CTRL_OSL` que valido la regla dice
«Licensor **hereby** grants You a **world-wide**, royalty-free»: es OTRA VARIANTE del
articulado. **El control positivo paso porque estaba escrito desde la regla y no desde el
corpus.** `135-D2` / `136-D1`, CUARTA VEZ, y la primera que llega a publicarse.

Este script mide el radio entero: v6 vs v8 sobre los 419 cuerpos.
"""
import os, sys, json, glob, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lector_concesion_v6 as V6
import lector_concesion_v8 as V8
from pasada137_mencion import parte

cambios, iguales = [], 0
for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
    for f in sorted(os.listdir(d)):
        p = os.path.join(d, f)
        if not os.path.isfile(p):
            continue
        txt = open(p, encoding="utf-8", errors="replace").read()
        c6, v6verbos = V6.concede(txt)[0], V6.concede(txt)[1]
        a8 = V8.analiza(txt)
        if bool(c6) != bool(a8["CONCEDE"]):
            k, rama, tipo, conv = parte(f)
            cambios.append({"fichero": f, "clave_repo": k, "tipo": tipo,
                            "familia_v8": a8["familia_NOMBRADA"], "via": a8["via_familia"],
                            "v6_CONCEDE": bool(c6), "v8_CONCEDE": bool(a8["CONCEDE"]),
                            "verbos_v6": v6verbos, "verbos_v8": a8["verbos"],
                            "titulo": a8["titulo"]})
        else:
            iguales += 1

perdidos = [c for c in cambios if c["v6_CONCEDE"] and not c["v8_CONCEDE"]]
ganados = [c for c in cambios if not c["v6_CONCEDE"] and c["v8_CONCEDE"]]
fam_perdidos = collections.Counter(c["familia_v8"] for c in perdidos)
repos_perdidos = sorted({c["clave_repo"] for c in perdidos})

out = {"defecto": "137-D4",
  "bar_de_la_136": "«0 regresiones DE FAMILIA» -- medida sobre el campo que el arreglo NO cambiaba",
  "n_cuerpos": iguales + len(cambios), "n_veredictos_iguales": iguales,
  "n_veredictos_que_CAMBIAN": len(cambios),
  "REGRESIONES_v6_concede_v8_NO": len(perdidos),
  "ganancias_v6_NO_v8_concede": len(ganados),
  "familias_de_las_regresiones": dict(fam_perdidos.most_common()),
  "repositorios_afectados": repos_perdidos,
  "n_repositorios_afectados": len(repos_perdidos),
  "detalle_regresiones": perdidos, "detalle_ganancias": ganados}
with open(os.path.join(AQUI, "pasada137_regresion.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

print("cuerpos:", iguales + len(cambios), "| veredictos iguales:", iguales,
      "| CAMBIAN:", len(cambios))
print("🔴 REGRESIONES (v6 concede, v8 NO):", len(perdidos),
      "en", len(repos_perdidos), "repositorios")
print("   familias:", dict(fam_perdidos.most_common()))
print("ganancias (v6 NO, v8 concede):", len(ganados))
print("\n--- LAS REGRESIONES, una a una ---")
for c in perdidos:
    print(f"  · {str(c['clave_repo']):<44} {str(c['tipo']):<12} fam={c['familia_v8']}")
    print(f"      v6 acreditaba: {c['verbos_v6']}")
    print(f"      v8 acredita  : {c['verbos_v8']}")
print("\n--- LAS GANANCIAS ---")
for c in ganados:
    print(f"  · {str(c['clave_repo']):<44} fam={c['familia_v8']}  v8: {c['verbos_v8']}")
