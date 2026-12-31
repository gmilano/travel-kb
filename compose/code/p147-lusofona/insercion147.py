#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion de los ocho bloques de la pasada 147, con asercion por fichero.

Convenciones MEDIDAS EN CODIGO en este repositorio (no copiadas de retail ni de media):
  - agents/trending.md : PREPEND en la linea 17 (antes de la cabecera de la 146)
  - repos/trending.md  : PREPEND en la linea 16
  - los otros seis     : APPEND al final
Ningun fichero se reescribe: 0 borrados. Se verifica con `git diff --numstat`.
"""
import pathlib, sys

RAIZ = pathlib.Path(__file__).resolve().parents[3]
BLOQ = pathlib.Path(__file__).resolve().parent / "bloques"

PREPEND = {  # fichero -> (linea 1-indexada donde insertar, bloque, prefijo esperado en esa linea)
    "agents/trending.md": (17, "agents_trending.md", "## 2026-12-31 — pasada 146"),
    "repos/trending.md":  (16, "repos_trending.md",  "## 2026-12-31 — pasada 146"),
}
APPEND = {
    "agents/top.md":          ("agents_top.md",        "## Pasada 147 (2026-12-31)"),
    "repos/foundations.md":   ("repos_foundations.md", "## Pasada 147 (2026-12-31)"),
    "verticals/solutions.md": ("verticals_solutions.md","## Pasada 147 (2026-12-31)"),
    "intel/trends.md":        ("intel_trends.md",      "## Añadido 2026-12-31 (pasada 147)"),
    "intel/market.md":        ("intel_market.md",      "## Tamaño de mercado — pasada 147"),
    "compose/patterns.md":    ("compose_patterns.md",  "## Patrón 318"),
}

ok = 0
for rel, (ln, bl, esperado) in PREPEND.items():
    p = RAIZ / rel
    lineas = p.read_text(encoding="utf-8").splitlines(keepends=True)
    actual = lineas[ln-1].rstrip("\n")
    assert actual.startswith(esperado), f"{rel}: linea {ln} es {actual[:60]!r}, se esperaba {esperado!r}"
    bloque = (BLOQ / bl).read_text(encoding="utf-8")
    nuevas = lineas[:ln-1] + [bloque] + lineas[ln-1:]
    p.write_text("".join(nuevas), encoding="utf-8")
    print(f"PREPEND ok  {rel:<26} linea {ln}")
    ok += 1

for rel, (bl, cab) in APPEND.items():
    p = RAIZ / rel
    txt = p.read_text(encoding="utf-8")
    assert cab not in txt, f"{rel}: la cabecera {cab!r} YA existe — no se re-inserta"
    bloque = (BLOQ / bl).read_text(encoding="utf-8")
    if not txt.endswith("\n"):
        txt += "\n"
    p.write_text(txt + bloque, encoding="utf-8")
    print(f"APPEND  ok  {rel:<26} (+{len(bloque.splitlines())} lineas)")
    ok += 1

print(f"\nCONTROLES: {ok}/8")
assert ok == 8
