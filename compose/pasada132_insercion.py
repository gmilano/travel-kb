#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion de la pasada 132 + TEST DE MULTIPLICIDAD DE LINEAS (`127-D8`, `128-D6`).

- Los DOS `trending.md` PREPEND en la primera cabecera `## 2026-` (ancla MEDIDA aqui).
- Los otros SEIS ficheros APPEND al EOF.
- Verifica que NINGUNA linea preexistente desaparece ni cambia de multiplicidad.
"""
import collections, json, os

B = "compose/pasada132_bloques"
PREPEND = {
    "agents/trending.md": f"{B}/agents_trending.md",
    "repos/trending.md":  f"{B}/repos_trending.md",
}
APPEND = {
    "agents/top.md":          f"{B}/agents_top.md",
    "repos/foundations.md":   f"{B}/repos_foundations.md",
    "verticals/solutions.md": f"{B}/verticals_solutions.md",
    "intel/market.md":        f"{B}/market.md",
    "intel/trends.md":        f"{B}/trends.md",
    "compose/patterns.md":    f"{B}/patterns.md",
}

informe = {"anclas_medidas_justo_antes": {}, "multiplicidad": {}}

def multiset(path):
    with open(path, encoding="utf-8") as fh:
        return collections.Counter(fh.read().splitlines())

for dest, src in PREPEND.items():
    antes = multiset(dest)
    with open(dest, encoding="utf-8") as fh:
        lineas = fh.read().splitlines(keepends=True)
    # ANCLA: primera cabecera '## 2026-', medida AHORA
    idx = next(i for i, l in enumerate(lineas) if l.startswith("## 2026-"))
    informe["anclas_medidas_justo_antes"][dest] = idx + 1  # 1-indexado
    bloque = open(src, encoding="utf-8").read()
    if not bloque.endswith("\n"):
        bloque += "\n"
    nuevas = lineas[:idx] + [bloque] + lineas[idx:]
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write("".join(nuevas))
    despues = multiset(dest)
    perdidas = {k: (v, despues.get(k, 0)) for k, v in antes.items()
                if despues.get(k, 0) < v}
    informe["multiplicidad"][dest] = {
        "modo": "PREPEND", "lineas_antes": sum(antes.values()),
        "lineas_despues": sum(despues.values()),
        "lineas_con_multiplicidad_REDUCIDA": perdidas,
        "OK": not perdidas,
    }

for dest, src in APPEND.items():
    antes = multiset(dest)
    bloque = open(src, encoding="utf-8").read()
    if not bloque.endswith("\n"):
        bloque += "\n"
    with open(dest, "a", encoding="utf-8") as fh:
        fh.write(bloque)
    despues = multiset(dest)
    perdidas = {k: (v, despues.get(k, 0)) for k, v in antes.items()
                if despues.get(k, 0) < v}
    informe["multiplicidad"][dest] = {
        "modo": "APPEND_EOF", "lineas_antes": sum(antes.values()),
        "lineas_despues": sum(despues.values()),
        "lineas_con_multiplicidad_REDUCIDA": perdidas,
        "OK": not perdidas,
    }

informe["TODOS_OK"] = all(v["OK"] for v in informe["multiplicidad"].values())
print(json.dumps(informe, indent=1, ensure_ascii=False))
