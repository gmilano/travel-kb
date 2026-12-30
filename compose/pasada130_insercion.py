#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Inserta los ocho bloques de la pasada 130 y PRUEBA que no se pierde nada.

CINCO ficheros APPEND AL EOF; los DOS `trending.md` PREPEND en la primera
cabecera `## 2026-`; `intel/market.md` APPEND AL EOF (no se tocan las cuatro
cabeceras `### <Región>`, de modo que sus coordenadas quedan como MEDICIÓN y no
como control reproducible -- `128-D3`).

🔴 El test correcto NO es `git diff --numstat` (`127-D8`, `128-D6`): es el TEST
DE MULTIPLICIDAD DE LÍNEAS -- cada línea del original debe seguir apareciendo al
menos tantas veces como antes.
"""
import collections, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(HERE)
BLO = os.path.join(HERE, "pasada130_bloques")

APPEND = {
 "agents/top.md": "agents_top.md",
 "repos/foundations.md": "repos_foundations.md",
 "verticals/solutions.md": "verticals.md",
 "intel/market.md": "market.md",
 "intel/trends.md": "trends.md",
 "compose/patterns.md": "patterns.md",
}
PREPEND = {
 "agents/trending.md": "agents_trending.md",
 "repos/trending.md": "repos_trending.md",
}


def multiplicidad(antes, despues):
    """Ninguna línea puede aparecer MENOS veces que antes."""
    a, d = collections.Counter(antes), collections.Counter(despues)
    return {l: (n, d.get(l, 0)) for l, n in a.items() if d.get(l, 0) < n}


if __name__ == "__main__":
    informe = {}
    for rel, blo in list(APPEND.items()) + list(PREPEND.items()):
        p = os.path.join(RAIZ, rel)
        antes = open(p, encoding="utf-8").read().splitlines()
        bloque = open(os.path.join(BLO, blo), encoding="utf-8").read().splitlines()
        if rel in APPEND:
            despues = antes + bloque
            ancla = "EOF (línea %d)" % len(antes)
        else:
            i = next(n for n, l in enumerate(antes) if l.startswith("## 2026-"))
            despues = antes[:i] + bloque + antes[i:]
            ancla = "línea %d (primera cabecera '## 2026-')" % (i + 1)
        perdidas = multiplicidad(antes, despues)
        if perdidas:
            sys.exit("🔴 %s: %d líneas perderían multiplicidad -- NO SE ESCRIBE NADA"
                     % (rel, len(perdidas)))
        with open(p, "w", encoding="utf-8") as fh:
            fh.write("\n".join(despues) + "\n")
        informe[rel] = {"ancla": ancla, "lineas_antes": len(antes),
                        "lineas_bloque": len(bloque), "lineas_despues": len(despues),
                        "lineas_perdidas": 0}
    print(json.dumps(informe, ensure_ascii=False, indent=1))
