#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 134 -- `134-P3`, nominacion 4 de la 133. CERO RED.

`133-P1` midio **51 de 151 REPOSITORIOS** recuperados. Pero la unidad que ve un lector de
esta KB no es el repositorio: es la **FILA**. Hay 289 filas publicadas con marcador de
no-concesion. Esta pieza cruza las dos listas y dice, **con fichero y numero de linea**,
cuantas celdas concretas afirman hoy algo que el fichero del repositorio contradice.

🔴 CUENTA, NO REESCRIBE (`128-P1`). Ninguna celda se toca en esta pasada.
"""
import json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]
MARCADOR = re.compile(r'NOASSERTION|SIN CONCESI[OÓ]N|SIN_CONCESION_LOCALIZABLE|'
                      r'sin concesi[oó]n localizable', re.I)
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([\w.-]+?)(?=[)\]\s`,/]|$)')

rec = json.load(open(os.path.join(AQUI, "pasada133_concesiones_reconstruido.json")))
veredictos = {}
for s, v in rec.items():
    veredictos.setdefault(v.get("veredicto", "?"), []).append(s)
print("VEREDICTOS de la 133 sobre %d slugs:" % len(rec),
      {k: len(v) for k, v in sorted(veredictos.items())})
# clave del json: `owner_repo`; las filas traen `owner/repo`
# 🔴 `134-D4`: la PRIMERA version comparaba `== "CONCEDE"` y el veredicto real es
# `CONCEDE:<familia>` (`CONCEDE:MIT`, `CONCEDE:None`...). La igualdad exacta devolvio
# **0 celdas contradichas**, y un 0 es indistinguible de «no pasa nada»: el resultado mas
# tranquilizador y el mas facil de publicar. Lo unico que lo atrapo fue IMPRIMIR EL REPARTO
# DE VEREDICTOS ANTES de filtrar. Regla: nunca comparar por igualdad un valor cuya FORMA
# no se ha impreso primero.
recuperados = {s for s, v in rec.items() if str(v.get("veredicto", "")).startswith("CONCEDE")}
fam_rec = {}
for s in recuperados:
    enc = [e for e in rec[s]["encontrados"] if e.get("CONCEDE_conS")]
    if not enc:
        enc = [e for e in rec[s]["encontrados"] if e.get("CONCEDE_sinS")]
    fam_rec[s] = (enc[0].get("familia"), enc[0].get("fichero"), enc[0].get("rama")) if enc else (None, None, None)
print("RECUPERADOS (veredicto CONCEDE): %d" % len(recuperados))


def norm(o, r):
    return ("%s_%s" % (o, r)).lower()

rec_norm = {norm(*s.split("_", 1)) if "_" in s else s.lower(): s for s in recuperados}
# el json ya viene como owner_repo: normalizamos su propia clave igual
rec_norm = {s.lower(): s for s in recuperados}

filas_marcador, contradichas = [], []
for f in FICHEROS:
    ruta = os.path.join(RAIZ, f)
    for i, linea in enumerate(open(ruta, encoding="utf-8"), 1):
        if not linea.lstrip().startswith("|"):
            continue
        if not MARCADOR.search(linea):
            continue
        slugs = [(o, r) for o, r in SLUG.findall(linea)]
        if not slugs:
            continue
        filas_marcador.append((f, i, slugs))
        for o, r in slugs:
            clave = ("%s_%s" % (o, r)).lower()
            if clave in rec_norm:
                real = rec_norm[clave]
                fam, fich, rama = fam_rec[real]
                contradichas.append({"fichero": f, "linea": i, "slug": "%s/%s" % (o, r),
                                     "familia_leida": fam, "en": "%s@%s" % (fich, rama),
                                     "celda": linea.strip()[:150]})
                break

print("\nFILAS de tabla con marcador de no-concesion Y slug: %d" % len(filas_marcador))
print("De esas, CONTRADICHAS por el fichero del repositorio: %d   (bar sellado: >= 30)"
      % len(contradichas))
por_fichero = {}
for c in contradichas:
    por_fichero[c["fichero"]] = por_fichero.get(c["fichero"], 0) + 1
print("\nreparto por fichero:")
for f, n in sorted(por_fichero.items(), key=lambda x: -x[1]):
    print("  %-26s %3d" % (f, n))
distintos = sorted({c["slug"] for c in contradichas})
print("\nrepositorios distintos implicados: %d" % len(distintos))
print("\n== las 12 primeras, con fichero y linea ==")
for c in contradichas[:12]:
    print("  %-26s:%-6d %-42s -> %s leido en %s" % (c["fichero"], c["linea"], c["slug"],
                                                    c["familia_leida"], c["en"]))
mas = {}
for c in contradichas:
    mas[c["slug"]] = mas.get(c["slug"], 0) + 1
print("\n== los 8 slugs con MAS celdas contradichas ==")
for s, n in sorted(mas.items(), key=lambda x: -x[1])[:8]:
    print("  %-46s %3d celdas" % (s, n))

json.dump({"filas_con_marcador_y_slug": len(filas_marcador),
           "celdas_contradichas": len(contradichas),
           "repos_distintos": len(distintos),
           "recuperados_133": len(recuperados),
           "por_fichero": por_fichero, "detalle": contradichas},
          open(os.path.join(AQUI, "pasada134_filas.json"), "w"), ensure_ascii=False, indent=1)
