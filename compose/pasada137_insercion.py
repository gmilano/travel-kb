#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137: insercion en los OCHO ficheros de contenido, con las convenciones MEDIDAS
en codigo para `travel` (no copiadas de retail ni de media).

  - `agents/trending.md` y `repos/trending.md`: PREPEND, seccion fechada nueva ARRIBA,
    justo antes del primer `## ` (frontmatter + titulo + blockquote de cabecera quedan).
  - los otros SEIS: APPEND al final.

CERO BORRADOS en los ocho: se comprueba con `git diff --numstat` al terminar.
"""
import os, sys, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
BLO = os.path.join(AQUI, "pasada137_bloques")

PREPEND = {"agents/trending.md": "agents_trending.md",
           "repos/trending.md": "repos_trending.md"}
APPEND = {"agents/top.md": "agents_top.md",
          "repos/foundations.md": "repos_foundations.md",
          "verticals/solutions.md": "verticals_solutions.md",
          "intel/market.md": "intel_market.md",
          "intel/trends.md": "intel_trends.md",
          "compose/patterns.md": "compose_patterns.md"}

def leer(p): return open(p, encoding="utf-8").read()

def main():
    cambios = []
    for rel, blo in PREPEND.items():
        p = os.path.join(RAIZ, rel)
        lineas = leer(p).splitlines(keepends=True)
        idx = next(i for i, l in enumerate(lineas) if l.startswith("## "))
        bloque = leer(os.path.join(BLO, blo)).rstrip("\n") + "\n\n"
        nuevas = lineas[:idx] + [bloque] + lineas[idx:]
        open(p, "w", encoding="utf-8").write("".join(nuevas))
        cambios.append((rel, "PREPEND", "antes de la linea %d" % (idx + 1)))
    for rel, blo in APPEND.items():
        p = os.path.join(RAIZ, rel)
        txt = leer(p)
        bloque = leer(os.path.join(BLO, blo))
        if not txt.endswith("\n"): txt += "\n"
        open(p, "w", encoding="utf-8").write(txt + bloque.rstrip("\n") + "\n")
        cambios.append((rel, "APPEND", "al final"))

    print("%-26s %-9s %s" % ("fichero", "modo", "donde"))
    for a, b, c in cambios: print("%-26s %-9s %s" % (a, b, c))

    # --- CERO BORRADOS en los ocho
    print()
    r = subprocess.run(["git", "diff", "--numstat", "--"] + list(PREPEND) + list(APPEND),
                       cwd=RAIZ, capture_output=True, text=True)
    print("%-26s %8s %8s" % ("fichero", "+", "-"))
    mal = []
    for ln in r.stdout.strip().splitlines():
        ad, de, f = ln.split("\t")
        print("%-26s %8s %8s" % (f, ad, de))
        if de != "0": mal.append(f)
    print()
    if mal:
        print("🔴 BORRADOS en:", mal); return 1
    print("CERO BORRADOS en los ocho: OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
