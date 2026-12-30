#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`141-P6` -- la rama de la que se leyo la licencia no esta escrita en la celda. CERO RED.

Poblacion contada ANTES de sellar: 80 repos vivos de `ramas_1742.tsv` cuya rama por defecto no es
ni `main` ni `master`, y los 80 aparecen en los 3 ficheros entregables.
Regla de «nombra una rama» SELLADA en `predictions_pasada141.md`, no tocada despues.
"""
import re, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
TSV = "compose/code/p139-recorte/ramas_1742.tsv"

raras = {}
for ln in open(TSV, encoding="utf-8"):
    s, r = ln.rstrip("\n").split("\t")[:2]
    if r not in ("main", "master", "NOEXISTE"):
        raras[s] = r

def formas_de_rama(linea, defecto):
    """Las tres formas selladas, contadas POR SEPARADO."""
    hit = {}
    if re.search(r'@\s*`?' + re.escape(defecto) + r'`?', linea) or re.search(r'@(main|master|develop)\b', linea):
        hit["@rama"] = True
    for cand in {defecto, "main", "master", "develop"}:
        if re.search(r'`' + re.escape(cand) + r'`', linea):
            hit["`rama`"] = True
    if re.search(r'\b(rama|branch)\b[^|]{0,30}?[`\w.-]{2,}', linea, re.I):
        hit["palabra rama/branch"] = True
    return hit

celdas = collections.defaultdict(list)
for f in DELIV:
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        if not line.lstrip().startswith("|"):
            continue
        for s in raras:
            if f"github.com/{s}" in line:
                celdas[s].append((f"{f}:{i}", line))

print("=== POBLACION (debe casar con el censo previo del sobre) ===")
print(f"repos vivos con rama por defecto != main/master : {len(raras)}   (sobre: 80)")
print(f"de esos, con al menos UNA celda entregable       : {len(celdas)}   (sobre: 80 de 80)")

sin, con, por_forma = [], [], collections.Counter()
for s, cs in celdas.items():
    formas = {}
    for ref, line in cs:
        for k in formas_de_rama(line, raras[s]):
            formas[k] = formas.get(k, 0) + 1
    if formas:
        con.append((s, raras[s], formas))
        for k in formas: por_forma[k] += 1
    else:
        sin.append((s, raras[s], len(cs)))

print(f"\n=== `141-P6` MEDIDO: {len(sin)} de {len(celdas)} NO tienen ni una celda que nombre una rama ===")
print("   (sellado: 71 · ACIERTO [60,78] · REFUTADA <=45 o ==80)")
print(f"   con al menos una celda que SI nombra una rama: {len(con)}")
print("\n   recuento POR FORMA (de los que si nombran):")
for k, v in por_forma.most_common():
    print(f"     {k:22s} {v}")

print("\n=== los 12 mas citados SIN rama en ninguna celda (los que mas cuestan) ===")
for s, r, n in sorted(sin, key=lambda x: -x[2])[:12]:
    print(f"   {s:46s} rama por defecto `{r}`  en {n} celdas, ninguna la nombra")

json.dump({"poblacion": len(raras), "con_celda": len(celdas), "sin_rama": len(sin),
           "con_rama": len(con), "por_forma": dict(por_forma),
           "lista_sin_rama": sorted([s for s, _, _ in sin])},
          open("compose/code/p141-contradiccion/rama141.json", "w"), indent=1)
