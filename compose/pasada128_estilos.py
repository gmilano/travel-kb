#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 128 (travel) -- CENSO DE ESTILOS, precondicion de la nominacion 1.

La nominacion 1 ordena: «sellese el bar TRAS contar cuantos estilos hay
representados en el corpus, no antes». Esto es ese conteo, y NADA MAS:
no juzga, no re-enumera, no puntua. Solo dice que ESTILOS existen.

`Patrón 246` dejo cuatro estilos sintacticos de otorgamiento:
  E1 permiso impersonal        (MIT / ISC / BSD)
  E2 concesion del licenciante (OSL / AFL / CC / MPL / Apache / EUPL)
  E3 articulado numerado       (GPL / AGPL / LGPL)
  E4 dedicacion al dominio publico (Unlicense / CC0)

Cada entrada de VERBO_OTORGA de `lector_concesion_v3.py` se adscribe a UN estilo.
Los cuerpos se cachean en compose/pasada128_cuerpos/ para no repetir red.
"""
import os, sys, json, csv, re, subprocess

R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
import lector_concesion_v3 as L

CACHE = os.path.join(R, "pasada128_cuerpos")
os.makedirs(CACHE, exist_ok=True)

# adscripcion de CADA verbo de v3 a uno de los cuatro estilos
ESTILO_DE_VERBO = {
 "MIT/ISC: «Permission is hereby granted»":              "E1_permiso_impersonal",
 "ISC: «Permission to use, copy, modify»":               "E1_permiso_impersonal",
 "BSD: «Redistribution and use … are permitted»":        "E1_permiso_impersonal",
 "Apache §2: «each Contributor (hereby) grants»":         "E2_concesion_licenciante",
 "OSL/AFL: «Licensor (hereby) grants You»":               "E2_concesion_licenciante",
 "CC: «Licensor hereby grants You»":                      "E2_concesion_licenciante",
 "MPL: «hereby granted … by each Contributor»":           "E2_concesion_licenciante",
 "EUPL: «hereby grants … a worldwide, royalty-free»":     "E2_concesion_licenciante",
 "GPL/AGPL/LGPL: articulado operativo":                   "E3_articulado_numerado",
 "Unlicense: dedicacion al dominio publico":              "E4_dedicacion",
}
ESTILOS = ["E1_permiso_impersonal", "E2_concesion_licenciante",
           "E3_articulado_numerado", "E4_dedicacion"]

def cache_path(slug, rama, ruta):
    return os.path.join(CACHE, "%s__%s__%s" % (slug.replace("/", "_"), rama,
                                               ruta.replace("/", "_")))

def cuerpo(slug, rama, ruta):
    p = cache_path(slug, rama, ruta)
    if os.path.exists(p):
        return open(p, encoding="utf-8", errors="replace").read(), "CACHE"
    txt, code = L.raw(slug, rama, ruta)
    if txt is None:
        return None, code
    open(p, "w", encoding="utf-8").write(txt)
    return txt, "RED"

def main():
    tsv = os.path.join(R, "pasada125_cardinalidad.tsv")
    filas = list(csv.DictReader(open(tsv, encoding="utf-8"), delimiter="\t"))
    conc = [f for f in filas if f["concede"] == "CONCESION"]
    rech = [f for f in filas if f["concede"].startswith("NO_CONCESION")]
    print("corpus: %d CONCESION + %d NO_CONCESION = %d filas"
          % (len(conc), len(rech), len(conc) + len(rech)))
    print()

    vistos, por_fila, fallo = {}, [], []
    print("%-50s %-11s %-6s %s" % ("slug/ruta", "familia", "orig", "estilos presentes"))
    print("-" * 110)
    for f in conc + rech:
        txt, via = cuerpo(f["slug"], f["rama"], f["ruta"])
        if txt is None:
            fallo.append({"slug": f["slug"], "ruta": f["ruta"], "http": via})
            print("%-50s %-11s %-6s 🔴 HTTP %s" % (
                ("%s/%s" % (f["slug"], f["ruta"]))[:50], f["familia"], "-", via))
            continue
        _, v, _, _ = L.concede(txt)
        es = sorted({ESTILO_DE_VERBO[n] for n in v if n in ESTILO_DE_VERBO})
        for e in es:
            vistos.setdefault(e, []).append(f["slug"])
        por_fila.append({"slug": f["slug"], "rama": f["rama"], "ruta": f["ruta"],
                         "clase_125": f["concede"], "familia_125": f["familia"],
                         "verbos": v, "estilos": es, "n_verbos": len(v),
                         "via": via})
        print("%-50s %-11s %-6s %s" % (
            ("%s/%s" % (f["slug"], f["ruta"]))[:50], f["familia"], via[:5],
            ", ".join(e.split("_")[0] for e in es) or "—"))

    print()
    print("=== CENSO DE ESTILOS (precondicion del bar de `128-P1`) ===")
    for e in ESTILOS:
        n = len(vistos.get(e, []))
        print("  %-28s %2d filas  %s" % (e, n, "✅ REPRESENTADO" if n else "🔴 AUSENTE"))
    presentes = [e for e in ESTILOS if vistos.get(e)]
    print()
    print("ESTILOS REPRESENTADOS EN EL CORPUS: %d de 4  -> %s"
          % (len(presentes), ", ".join(presentes)))
    print("ESTILOS AUSENTES: %d -> %s"
          % (4 - len(presentes),
             ", ".join(e for e in ESTILOS if not vistos.get(e)) or "ninguno"))
    print("filas con MAS DE UN verbo (insumo de `128-P3`): %d"
          % sum(1 for f in por_fila if f["n_verbos"] > 1))
    print("fallos de red: %d" % len(fallo))

    json.dump({"estilos_representados": presentes,
               "n_estilos_representados": len(presentes),
               "estilos_ausentes": [e for e in ESTILOS if not vistos.get(e)],
               "filas_por_estilo": {e: vistos.get(e, []) for e in ESTILOS},
               "por_fila": por_fila, "fallo_de_red": fallo},
              open(os.path.join(R, "pasada128_estilos.json"), "w"),
              indent=1, ensure_ascii=False)

main()
