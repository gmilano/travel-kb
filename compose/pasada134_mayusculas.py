#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 134 -- `134-P4`, version ACOTADA de la nominacion 3 de la 133. CON RED.

`Patrón 270`: una rejilla de grafias que varia el NOMBRE y no la EXTENSION no prueba
ausencia -- `LICENSE.TXT` recupero a `Project-OSRM/osrm-backend` tras 30 sondas fallidas.

La nominacion pedia barrer los ~100 slugs sin concesion localizable: ~1.000 peticiones.
Esta pasada barre una MUESTRA DECLARADA DE 30, elegida de forma determinista (los 30
primeros en orden alfabetico de los 93 que la 133 dejo `SIN_CONCESION_LOCALIZABLE`), con
5 grafias en MAYUSCULAS x 2 ramas = ~300 peticiones. **La muestra y el coste se declaran
antes de pedir nada.**
"""
import json, os, subprocess, sys, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("V6", os.path.join(AQUI, "lector_concesion_v6.py"))
V6 = importlib.util.module_from_spec(spec); spec.loader.exec_module(V6)
if not V6.autotest():
    sys.exit("controles no pasan")

rec = json.load(open(os.path.join(AQUI, "pasada133_concesiones_reconstruido.json")))
sin = sorted(s for s, v in rec.items() if v.get("veredicto") == "SIN_CONCESION_LOCALIZABLE")
print("\nPOBLACION sin concesion localizable: %d" % len(sin))
MUESTRA = sin[:30]
print("MUESTRA DECLARADA (30, los primeros en orden alfabetico):")
for s in MUESTRA: print("   ", s)

GRAFIAS = ["LICENSE.TXT", "LICENCE.TXT", "COPYING.TXT", "LICENSE.MD", "README.MD"]
RAMAS = ["main", "master"]
# clave `owner_repo` -> `owner/repo`: el owner puede llevar `_`, asi que se usa el primer
# encontrado en el json de la 133, que guarda el slug tal cual se pidio.
out, recuperados, pedidas = {}, [], 0
for clave in MUESTRA:
    slug = clave.replace("_", "/", 1)
    hallado = None
    for rama in RAMAS:
        for g in GRAFIAS:
            pedidas += 1
            cuerpo, code = V6.raw(slug, rama, g)
            if cuerpo is None:
                continue
            a = V6.analiza(cuerpo)
            if a["CONCEDE"]:
                hallado = {"rama": rama, "fichero": g, "familia": a["familia_NOMBRADA"],
                           "bytes": a["bytes"], "verbos": a["verbos"], "titulo": a["titulo"]}
                break
        if hallado:
            break
    out[slug] = hallado or "sigue sin concesion localizable"
    if hallado:
        recuperados.append(slug)
        print("  ✅ %-44s %s@%s -> %s (%dB)" % (slug, hallado["fichero"], hallado["rama"],
                                               hallado["familia"], hallado["bytes"]))

print("\nPETICIONES realizadas: %d" % pedidas)
print("RECUPERADOS: %d de 30   (bar sellado: >= 1)" % len(recuperados))
json.dump({"poblacion": len(sin), "muestra": MUESTRA, "grafias": GRAFIAS, "ramas": RAMAS,
           "peticiones": pedidas, "recuperados": recuperados, "detalle": out},
          open(os.path.join(AQUI, "pasada134_mayusculas.json"), "w"),
          ensure_ascii=False, indent=1)
