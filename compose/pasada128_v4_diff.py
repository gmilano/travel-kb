#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 128 -- diferencial v3 vs v4 y barrido de las 33 filas CC0 publicadas.

Dos preguntas distintas, y la segunda es la que importa:
  1. v4 arregla los dos defectos SIN romper nada del corpus de 34?
  2. de los 33 repositorios con celda CC0 que esta KB PUBLICA, a cuantos
     les cambia el veredicto? (el corpus de 34 NO contiene ni una fila CC0:
     por eso el defecto sobrevivio tantas pasadas)
"""
import os, sys, json, csv, re, subprocess
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
import lector_concesion_v3 as V3
import lector_concesion_v4 as V4
import pasada128_estilos as E

CONTROLES = [("E1","MIT","text/MIT.txt"), ("E2","Apache-2.0","text/Apache-2.0.txt"),
             ("E3","GPL-3.0-only","text/GPL-3.0-only.txt"),
             ("E4","Unlicense","text/Unlicense.txt"), ("E4","CC0-1.0","text/CC0-1.0.txt"),
             # controles NUEVOS que v3 nunca tuvo
             ("E3","AGPL-3.0-only","text/AGPL-3.0-only.txt"),
             ("E3","LGPL-3.0-only","text/LGPL-3.0-only.txt"),
             ("E2","MPL-2.0","text/MPL-2.0.txt"),
             ("E1","ISC","text/ISC.txt"), ("E1","BSD-3-Clause","text/BSD-3-Clause.txt")]

print("=== CONTROLES POSITIVOS: v3 vs v4 (10 textos canonicos SPDX) ===")
print("%-16s %-9s %-9s %s" % ("licencia", "v3", "v4", "verbos v4"))
print("-" * 104)
reg = []
for est, lic, ruta in CONTROLES:
    txt, via = E.cuerpo("spdx/license-list-data", "main", ruta)
    if txt is None:
        print("%-16s 🔴 HTTP %s" % (lic, via)); continue
    o3, v3v, _, _ = V3.concede(txt)
    o4, v4v, _, _ = V4.concede(txt)
    reg.append({"licencia": lic, "v3": o3, "v4": o4, "verbos_v4": v4v})
    flag = "" if o4 else "  🔴 SIGUE SIN CONCEDER"
    chg  = "  ⬅ ARREGLADO" if (o4 and not o3) else ("  🔴 ROTO" if (o3 and not o4) else "")
    print("%-16s %-9s %-9s %s%s%s" % (lic, "si" if o3 else "NO", "si" if o4 else "NO",
                                      " | ".join(v4v)[:46] or "—", chg, flag))

print()
print("=== DIFERENCIAL sobre el corpus de 34 filas ===")
filas = list(csv.DictReader(open(os.path.join(R,"pasada125_cardinalidad.tsv"),
                                 encoding="utf-8"), delimiter="\t"))
cambia_veredicto, cambia_verbos = [], []
for f in filas:
    txt, _ = E.cuerpo(f["slug"], f["rama"], f["ruta"])
    if txt is None: continue
    o3, v3v, _, _ = V3.concede(txt)
    o4, v4v, _, _ = V4.concede(txt)
    if o3 != o4:
        cambia_veredicto.append({"fila": f["slug"]+"/"+f["ruta"], "v3": o3, "v4": o4})
    if v3v != v4v:
        cambia_verbos.append({"fila": f["slug"]+"/"+f["ruta"], "familia": f["familia"],
                              "v3": v3v, "v4": v4v})
print("filas cuyo VEREDICTO cambia: %d  <- debe ser 0 (arreglo de EXPLICACION, no de veredicto)"
      % len(cambia_veredicto))
for c in cambia_veredicto: print("   🔴 %s" % c)
print("filas cuya LISTA DE VERBOS se corrige: %d" % len(cambia_verbos))
for c in cambia_verbos[:8]:
    print("   · %-46s %s -> %s" % (c["fila"][:46], len(c["v3"]), len(c["v4"])))

# ---------------------------------------- las 33 filas CC0 publicadas
print()
print("=== BARRIDO: los repositorios con celda CC0 que esta KB PUBLICA ===")
slugs = [l.strip() for l in open(os.path.join(R, "pasada128_cc0_slugs.txt"),
                                 encoding="utf-8") if l.strip()]
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "LICENCE", "LICENSE.LESSER"]
RAMAS = ["main", "master"]
res = []
for s in slugs:
    hallado = None
    for rama in RAMAS:
        for g in GRAFIAS:
            txt, via = E.cuerpo(s, rama, g)
            if txt is not None and len(txt.strip()) > 40:
                hallado = (rama, g, txt); break
        if hallado: break
    if not hallado:
        res.append({"slug": s, "estado": "SIN_FICHERO_EN_%d_GRAFIAS_x2_RAMAS" % len(GRAFIAS)})
        print("%-52s 🔴 sin fichero en %d grafias x 2 ramas" % (s[:52], len(GRAFIAS)))
        continue
    rama, g, txt = hallado
    fam3, _ = V3.familia(txt); o3, _, _, _ = V3.concede(txt)
    fam4, _ = V4.familia(txt); o4, v4v, _, _ = V4.concede(txt)
    res.append({"slug": s, "rama": rama, "ruta": g, "bytes": len(txt.encode()),
                "familia": fam4, "v3_CONCEDE": o3, "v4_CONCEDE": o4, "verbos_v4": v4v})
    marca = "  ⬅ ARREGLADO" if (o4 and not o3) else ""
    print("%-52s %-6s %-13s %-7d v3=%-3s v4=%-3s%s"
          % (s[:52], rama, str(fam4)[:13], len(txt.encode()),
             "si" if o3 else "NO", "si" if o4 else "NO", marca))

arregladas = [r for r in res if r.get("v4_CONCEDE") and not r.get("v3_CONCEDE")]
cc0 = [r for r in res if r.get("familia") == "CC0"]
sinfich = [r for r in res if r.get("estado")]
print()
print("repos barridos: %d · con fichero: %d · sin fichero: %d"
      % (len(res), len(res)-len(sinfich), len(sinfich)))
print("familia leida CC0: %d" % len(cc0))
print("🥇 veredicto ARREGLADO por v4 (v3 decia NO CONCEDE, v4 dice CONCEDE): %d" % len(arregladas))
for a in arregladas: print("   ⬅ %s (%s, %d B)" % (a["slug"], a["familia"], a["bytes"]))

json.dump({"controles": reg, "cambia_veredicto_corpus34": cambia_veredicto,
           "cambia_verbos_corpus34": cambia_verbos, "barrido_cc0": res,
           "n_arregladas": len(arregladas), "arregladas": arregladas,
           "n_sin_fichero": len(sinfich)},
          open(os.path.join(R, "pasada128_v4_diff.json"), "w"), indent=1, ensure_ascii=False)
