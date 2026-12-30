#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 127 (travel) -- `127-P1`: re-enumerar con la REGLA DEL VERBO las 29 filas
`CONCESION` de `pasada125_cardinalidad.tsv`, y las 5 rechazadas.

Los controles de `lector_concesion_v3.py` se corren ANTES de tocar la red.
"""
import os, sys, json, csv

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lector_concesion_v3 as L

R = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(R, "pasada125_cardinalidad.tsv")
CUERPOS = os.path.join(R, "pasada126_cuerpos")

if not L.autotest():
    sys.exit("🔴 controles no pasan -- no se mide nada")
print()

filas = list(csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t"))
conc = [f for f in filas if f["concede"] == "CONCESION"]
rech = [f for f in filas if f["concede"].startswith("NO_CONCESION")]
print("filas CONCESION: %d · filas NO_CONCESION: %d" % (len(conc), len(rech)))
print()

res, dejan, siguen, fallo_red = [], [], [], []
print("%-52s %-10s %-9s %-9s %s" % ("slug/ruta", "fam.125", "fam.127", "CONCEDE", "nota"))
print("-" * 112)
for f in conc:
    cuerpo, code = L.raw(f["slug"], f["rama"], f["ruta"])
    if cuerpo is None:
        fallo_red.append({"slug": f["slug"], "ruta": f["ruta"], "http": code})
        print("%-52s %-10s %-9s %-9s %s" % (
            ("%s/%s" % (f["slug"], f["ruta"]))[:52], f["familia"], "-", "-",
            "🔴 HTTP %s -- NO se juzga" % code))
        continue
    a = L.analiza(cuerpo)
    fila = {"slug": f["slug"], "rama": f["rama"], "ruta": f["ruta"],
            "familia_125": f["familia"], "familia_127": a["familia_NOMBRADA"],
            "CONCEDE": a["CONCEDE"], "verbos": a["verbos"],
            "punteros": a["punteros"], "niegan": a["niegan"], "bytes": a["bytes"]}
    res.append(fila)
    (siguen if a["CONCEDE"] else dejan).append(fila)
    print("%-52s %-10s %-9s %-9s %s" % (
        ("%s/%s" % (f["slug"], f["ruta"]))[:52], f["familia"],
        a["familia_NOMBRADA"], "si" if a["CONCEDE"] else "🔴 NO",
        (a["verbos"][0][:46] if a["verbos"] else "sin verbo; punteros=%d" % len(a["punteros"]))))

print()
print("=== las 5 RECHAZADAS por la 125/126 (cuerpos ya guardados, CERO RED) ===")
print("%-52s %-10s %-9s %s" % ("fichero", "familia", "CONCEDE", "verbo/puntero"))
rech_res = []
for nom in sorted(os.listdir(CUERPOS)):
    p = os.path.join(CUERPOS, nom)
    if not os.path.isfile(p):
        continue
    a = L.analiza(open(p, encoding="utf-8", errors="replace").read())
    rech_res.append(dict(a, fichero=nom))
    print("%-52s %-10s %-9s %s" % (nom[:52], a["familia_NOMBRADA"],
          "si" if a["CONCEDE"] else "🔴 NO",
          (a["verbos"][0][:40] if a["verbos"] else
           (a["punteros"][0][:40] if a["punteros"] else "ni verbo ni puntero"))))

out = {
 "n_CONCESION_declaradas": len(conc),
 "n_juzgadas": len(res),
 "n_fallo_de_red_NO_juzgadas": len(fallo_red),
 "fallo_de_red": fallo_red,
 "DEJAN_de_conceder": len(dejan),
 "siguen_concediendo": len(siguen),
 "las_que_dejan": dejan,
 "cambio_de_familia": [x for x in res if x["familia_125"] not in (x["familia_127"] or "")
                       and (x["familia_127"] or "") not in x["familia_125"]],
 "rechazadas_5": rech_res,
 "de_las_5_CONCEDEN": sum(1 for x in rech_res if x["CONCEDE"]),
}
print()
print(json.dumps({k: v for k, v in out.items() if k != "las_que_dejan"},
                 ensure_ascii=False, indent=1)[:1200])
json.dump(out, open(os.path.join(R, "pasada127_reenumera.json"), "w"),
          ensure_ascii=False, indent=1)
