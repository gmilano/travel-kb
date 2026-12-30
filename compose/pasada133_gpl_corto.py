#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 — EL AVISO CORTO DE LA GPL: nombra familia y el lector NO ve el verbo.

`opentripplanner/OpenTripPlanner` trae un `LICENSE` de 2.195 B que dice
«This program is free software: you can redistribute it and/or modify it under the
terms of the GNU Lesser General Public License» -- **eso ES una concesion**, y es la
forma que la propia FSF recomienda pegar. El lector la archiva como PUNTERO porque
su tabla de verbos solo tiene el ARTICULADO de la GPL integra, no el aviso corto.

CERO RED.
"""
import json, os, re, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("L", os.path.join(AQUI, "lector_concesion_v5.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

# El verbo del AVISO CORTO que la FSF publica en «How to Apply These Terms».
AVISO_CORTO = re.compile(
    r'is free software[:;,]?\s*(you|and)\s*can\s*redistribute\s*it\s*and/or\s*modify',
    re.I | re.S)

vistos = {}
for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
    for p in sorted(glob.glob(os.path.join(d, "*"))):
        if os.path.isfile(p):
            vistos[os.path.basename(p)] = p

print("=== CONTROLES ===")
pos = "This program is free software: you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License"
neg = "Permission is hereby granted, free of charge, to any person obtaining a copy"
print(f"  CONTROL + (aviso corto GPL) -> {bool(AVISO_CORTO.search(pos))}  {'OK' if AVISO_CORTO.search(pos) else 'FALLA'}")
print(f"  CONTROL - (MIT, no es aviso) -> {bool(AVISO_CORTO.search(neg))}  {'OK' if not AVISO_CORTO.search(neg) else 'FALLA'}")

afectados = []
for nom, ruta in sorted(vistos.items()):
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    fam, via = L.familia(txt)
    ok, v, q, g = L.concede(txt)
    if (not ok) and AVISO_CORTO.search(txt):
        afectados.append({"cuerpo": nom, "familia_nombrada": fam,
                          "bytes": len(txt.encode()), "punteros": q})
print(f"\ncuerpos cacheados: {len(vistos)}")
print(f"NO CONCEDE segun el lector PERO traen el aviso corto de la GPL: {len(afectados)}\n")
for a in afectados:
    print(f"  🔴 {a['cuerpo'][:60]:60s} familia={a['familia_nombrada']}  {a['bytes']}B")
json.dump({"n_cuerpos": len(vistos), "n_afectados": len(afectados),
           "afectados": afectados},
          open(os.path.join(AQUI, "pasada133_gpl_corto.json"), "w",
               encoding="utf-8"), indent=1, ensure_ascii=False)
