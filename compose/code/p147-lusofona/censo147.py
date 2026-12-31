#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Censo PRE-SELLO de la pasada 147. CERO RED.

Regla heredada de la 139 y endurecida por la nominacion 1 de la 147:
la poblacion se CUENTA, con el comando que la produce, ANTES de proponer el bar.
Las tres ultimas pasadas estrella murieron en el paso de poblacion.

Regla de la nominacion 5 (146-D3): las referencias se emiten como SLUG + CONTENIDO,
nunca como fichero:linea, porque esta KB crece 50-236 lineas por fichero y por pasada.
"""
import re, json, sys, pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[3]
ENTREGABLES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
               "repos/trending.md", "verticals/solutions.md",
               "intel/market.md", "intel/trends.md", "compose/patterns.md"]

# frases de AUSENCIA, en minusculas; se buscan en la linea entera
AUSENCIA = ["sin licencia", "sin concesion", "sin concesión",
            "ninguna concesion", "ninguna concesión", "sin fichero de licencia"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*)')

def norm(s):
    return s.lower()

def main():
    res = {"entregables": {}, "pares_ausencia": [], "controles": {}}
    todos_slugs = set()
    for rel in ENTREGABLES:
        p = RAIZ / rel
        lineas = p.read_text(encoding="utf-8").splitlines()
        res["entregables"][rel] = len(lineas)
        for i, ln in enumerate(lineas, 1):
            for s in SLUG.findall(ln):
                todos_slugs.add(s.rstrip('.').rstrip(')'))
            low = norm(ln)
            if not any(f in low for f in AUSENCIA):
                continue
            slugs = [s.rstrip('.').rstrip(')') for s in SLUG.findall(ln)]
            if not slugs:
                continue
            # es FILA DE TABLA?
            fila = ln.lstrip().startswith("|")
            res["pares_ausencia"].append({
                "fichero": rel, "linea_SOLO_DIAGNOSTICO": i, "fila_tabla": fila,
                "slugs": slugs, "n_slugs": len(slugs),
                "contenido": ln.strip()[:400],
            })
    res["controles"]["n_entregables_leidos"] = len(res["entregables"])
    res["controles"]["slugs_distintos_en_los_ocho"] = len(todos_slugs)
    pa = res["pares_ausencia"]
    res["controles"]["lineas_con_frase_y_slug"] = len(pa)
    res["controles"]["de_ellas_fila_de_tabla"] = sum(1 for r in pa if r["fila_tabla"])
    res["controles"]["de_ellas_con_1_slug"] = sum(1 for r in pa if r["n_slugs"] == 1)
    res["controles"]["de_ellas_con_2_o_mas"] = sum(1 for r in pa if r["n_slugs"] >= 2)
    uni = {}
    for r in pa:
        for s in r["slugs"]:
            uni.setdefault(s, []).append(r["fichero"])
    res["controles"]["slugs_distintos_en_ausencia"] = len(uni)
    res["slugs_ausencia"] = sorted(uni)
    # CONTROL POSITIVO: una linea conocida con >=2 slugs (trio SENAPRED)
    trio = [r for r in pa if any("senapred" in s.lower() for s in r["slugs"])]
    res["controles"]["POSITIVO_trio_senapred_encontrado"] = len(trio) > 0
    res["controles"]["POSITIVO_trio_n_slugs"] = trio[0]["n_slugs"] if trio else 0
    res["trio_senapred"] = trio
    # CONTROL NEGATIVO: el frontmatter no trae slug
    fm = (RAIZ / "repos/foundations.md").read_text(encoding="utf-8").splitlines()[:5]
    res["controles"]["NEGATIVO_frontmatter_sin_slug"] = not any(SLUG.findall(l) for l in fm)
    # CONTROL NEGATIVO 2: una frase inexistente no encuentra nada
    txt = (RAIZ / "repos/foundations.md").read_text(encoding="utf-8").lower()
    res["controles"]["NEGATIVO_frase_inventada_no_aparece"] = ("sin concesion galactica" not in txt)
    print(json.dumps(res, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
