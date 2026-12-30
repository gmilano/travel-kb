#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 — LA CLASE PELIGROSA: cuerpos que CONCEDEN y cuya familia el lector
NO SABE NOMBRAR. Mide el tamano de la clase y cuantos son NO COMERCIALES.

🔑 Es el GEMELO INVERSO de `132-D1`. Alli el lector decia «sin concesion» sobre una
licencia permisiva: falsa alarma, CONSERVADORA. Aqui dice «CONCEDE» sin nombrar
familia sobre una licencia NO COMERCIAL: falsa tranquilidad, PELIGROSA.
**Una falsa concesion invita a usar; una falsa ausencia solo retrasa.**

CERO RED: solo cuerpos cacheados.
"""
import json, os, re, glob, collections, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("L", os.path.join(AQUI, "lector_concesion_v5.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

# Terminos que hacen una licencia INUTILIZABLE para un entregable de cliente.
NO_COMERCIAL = re.compile(r'NonCommercial|Noncommercial|non-commercial|'
                          r'PolyForm Noncommercial|Sustainable Use License', re.I)

dirs = sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos")))
vistos = {}
for d in dirs:
    for p in sorted(glob.glob(os.path.join(d, "*"))):
        if os.path.isfile(p):
            vistos[os.path.basename(p)] = p

filas = []
for nom, ruta in sorted(vistos.items()):
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    fam, via = L.familia(txt)
    ok, v, q, g = L.concede(txt)
    if ok and fam is None:
        nc = bool(NO_COMERCIAL.search(txt))
        filas.append({"cuerpo": nom, "bytes": len(txt.encode()),
                      "primera_linea": next((l.strip() for l in txt.splitlines()
                                             if l.strip()), ""),
                      "NO_COMERCIAL": nc, "verbos": v})

nc = [f for f in filas if f["NO_COMERCIAL"]]
print(f"cuerpos cacheados: {len(vistos)}")
print(f"CONCEDE con familia NO NOMBRADA: {len(filas)}")
print(f"  de ellos NO COMERCIALES: {len(nc)}  <<< inutilizables por un estudio\n")
for f in filas:
    marca = "🔴 NO COMERCIAL" if f["NO_COMERCIAL"] else "  "
    print(f"{marca:18s} {f['cuerpo'][:58]:58s} {f['bytes']:6d}B  «{f['primera_linea'][:52]}»")
json.dump({"n_cuerpos": len(vistos), "n_concede_sin_nombre": len(filas),
           "n_no_comercial": len(nc), "filas": filas},
          open(os.path.join(AQUI, "pasada133_concede_sin_nombre.json"), "w",
               encoding="utf-8"), indent=1, ensure_ascii=False)
