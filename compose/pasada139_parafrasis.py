#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`139-P3` -- el canal de PARAFRASIS sobre TODO el corpus de cuerpos. CERO RED."""
import os, re, json, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("V9", os.path.join(AQUI, "lector_concesion_v9.py"))
V9 = importlib.util.module_from_spec(spec); spec.loader.exec_module(V9)

p, fallos = V9.autotest()
assert not fallos, f"CONTROLES CAIDOS, no se lee veredicto: {fallos}"
print(f"controles: {p}/{p} OK -- se procede")

cuerpos = sorted(glob.glob(os.path.join(AQUI, "pasada1*_cuerpos", "*")))
# Solo ficheros de CONCESION: un README no es una concesion (`Patron 279`).
lic = [c for c in cuerpos if re.search(r'(LICEN[CS]E|COPYING|LICENCE)', os.path.basename(c), re.I)]
print(f"cuerpos en disco: {len(cuerpos)} | ficheros de concesion: {len(lic)}")

res, rescata, ya = [], [], []
for c in lic:
    try: t = open(c, encoding="utf-8", errors="replace").read()
    except Exception as e: continue
    r = V9.analiza9(t)
    fila = {"fichero": os.path.relpath(c, AQUI), "bytes": r["bytes"],
            "v8_familia": r["familia_NOMBRADA"], "v8_via": r["via_familia"],
            "articulado": r["articulado_presente"], "PARAFRASIS": r["PARAFRASIS"],
            "familia_EFECTIVA": r["familia_EFECTIVA"], "via_EFECTIVA": r["via_EFECTIVA"],
            "frase": r["frase_parafrasis"]}
    res.append(fila)
    # RESCATE = v8 no sabia nombrarlo (o solo por MENCION) y la parafrasis SI lo nombra
    if r["PARAFRASIS"] and r["via_familia"] not in ("TITULO", "CABECERA"):
        rescata.append(fila)
    elif r["PARAFRASIS"]:
        ya.append(fila)

print(f"\nRESCATADOS por PARAFRASIS (v8 no los nombraba en cabecera): {len(rescata)}")
for f in rescata:
    print(f"  {f['fichero']}  v8={f['v8_familia']}/{f['v8_via']} -> {f['PARAFRASIS']}")
print(f"\nYa nombrados en cabecera y ademas con parafrasis: {len(ya)}")
# residuo
otra = [f for f in res if f["familia_EFECTIVA"] == "OTRA"]
print(f"\nRESIDUO `OTRA` tras la parafrasis: {len(otra)} de {len(res)}")
json.dump({"prediccion_139_P3": "los 3 cuerpos openimis -> AGPL-3.0 por parafrasis, OTRA excluida de IGUAL",
           "controles": f"{p}/{p}", "ficheros_concesion": len(lic),
           "rescatados": len(rescata), "residuo_OTRA": len(otra), "total": len(res),
           "filas_rescatadas": rescata, "todas": res},
          open(os.path.join(AQUI, "pasada139_parafrasis.json"), "w"), indent=1, ensure_ascii=False)
