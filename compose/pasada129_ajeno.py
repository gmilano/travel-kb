#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 129 (travel) -- `129-P4`: la concesion desplazada, barrida.

Discriminante de `Receta P128-1` paso 3: el fichero nombra un `owner/repo`
distinto del propio? Aplicado a los 81 cuerpos cacheados.
`legalize-dev/legalize-eu` ya esta declarado por la 128 y NO cuenta.
Cero red.
"""
import os, re, json

R  = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(R)
C  = os.path.join(R, "pasada128_cuerpos")

SLUG_EN_TEXTO = re.compile(r'github\.com/([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+)')
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md",
            "repos/trending.md","verticals/solutions.md","intel/market.md",
            "intel/trends.md","compose/patterns.md"]
TXT = {f: open(os.path.join(KB, f), encoding="utf-8").read() for f in FICHEROS}

def propio(nombre):
    """`owner_repo__rama__fichero` -> (owner, repo). El separador es `__`."""
    partes = nombre.split("__")
    if len(partes) < 3: return None
    cab = partes[0]
    if "_" not in cab: return None
    owner, repo = cab.split("_", 1)
    return owner, repo

res = {"cuerpos": [], "ajenos": [], "resumen": {}}
for n in sorted(os.listdir(C)):
    p = propio(n)
    if not p: continue
    owner, repo = p
    try:
        t = open(os.path.join(C, n), encoding="utf-8", errors="replace").read()
    except Exception as e:
        continue
    hallados = set()
    for o, rp in SLUG_EN_TEXTO.findall(t):
        rp = rp.rstrip(".,;:)")
        # el nombre en cache sustituye `/` por `_`: comparamos insensible a eso
        if o.lower() == owner.lower() and rp.lower() == repo.lower().replace("_", "-"):
            continue
        if o.lower() == owner.lower() and rp.lower() == repo.lower():
            continue
        hallados.add("%s/%s" % (o, rp))
    # descartar dominios de la propia licencia (creativecommons, spdx, gnu...)
    hallados = {h for h in hallados
                if not h.lower().startswith(("spdx/", "creativecommons/"))}
    e = {"cache": n, "propio": "%s/%s" % (owner, repo),
         "slugs_ajenos": sorted(hallados)}
    res["cuerpos"].append(e)
    if hallados:
        # sostiene una celda publicada de esta KB?
        celdas = []
        for f in FICHEROS:
            for i, l in enumerate(TXT[f].splitlines(), 1):
                if re.search(r'\]\(https://github\.com/%s[)/]' % re.escape(e["propio"]), l) \
                   and l.lstrip().startswith("|"):
                    celdas.append("%s:%d" % (f, i))
        e["celdas_publicadas"] = celdas
        e["ya_declarado_por_la_128"] = e["propio"].lower() == "legalize-dev/legalize-eu"
        res["ajenos"].append(e)

nuevos = [e for e in res["ajenos"] if not e["ya_declarado_por_la_128"]]
con_celda = [e for e in nuevos if e["celdas_publicadas"]]
res["resumen"] = {
    "n_cuerpos_analizados": len(res["cuerpos"]),
    "n_con_slug_ajeno": len(res["ajenos"]),
    "n_con_slug_ajeno_SIN_contar_legalize_eu": len(nuevos),
    "n_de_esos_que_sostienen_celda_publicada": len(con_celda)}
json.dump(res, open(os.path.join(R, "pasada129_ajeno.json"), "w",
                    encoding="utf-8"), indent=1, ensure_ascii=False)

print("=== 129-P4  concesion desplazada ===")
for k, v in res["resumen"].items(): print("  %-52s %s" % (k, v))
print()
for e in res["ajenos"]:
    print("%-46s  ajenos=%s" % (e["propio"], ", ".join(e["slugs_ajenos"])[:110]))
    print("     celdas publicadas: %s%s" % (", ".join(e["celdas_publicadas"][:4]) or "NINGUNA",
                                            "   [YA DECLARADO 128]" if e["ya_declarado_por_la_128"] else ""))
