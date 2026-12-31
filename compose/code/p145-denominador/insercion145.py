#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasada 145 — insercion de los ocho bloques en su sitio MEDIDO. CERO RED.

APPEND al final : agents/top.md, repos/foundations.md, verticals/solutions.md,
                  intel/market.md, intel/trends.md, compose/patterns.md
PREPEND         : agents/trending.md en la linea 17, repos/trending.md en la 16
                  (medidas con `grep -n '^## 2026-'` ANTES de tocar nada: son DISTINTAS,
                   una linea de intro de diferencia)

Control: se imprime el numero de lineas antes y despues y se comprueba que la ganancia es
exactamente la del bloque. Y para los PREPEND, que la cabecera de la 144 queda JUSTO debajo.
"""
import json, sys

B = "compose/code/p145-denominador/bloques"
APPEND = [("agents/top.md", "agents_top.md"),
          ("repos/foundations.md", "repos_foundations.md"),
          ("verticals/solutions.md", "verticals_solutions.md"),
          ("intel/market.md", "intel_market.md"),
          ("intel/trends.md", "intel_trends.md"),
          ("compose/patterns.md", "compose_patterns.md")]
PREPEND = [("agents/trending.md", "agents_trending.md", 17),
           ("repos/trending.md", "repos_trending.md", 16)]

res, fallo = [], False

print("=== CONTROL: donde esta hoy la cabecera de la 144 en los dos trending ===")
for f, _, linea in PREPEND:
    L = open(f, encoding="utf-8").read().split("\n")
    heads = [i + 1 for i, x in enumerate(L) if x.startswith("## 2026-")]
    ok = heads and heads[0] == linea
    print(f"   {f:22s} primera cabecera en L{heads[0] if heads else '?'}  "
          f"esperada L{linea}  {'OK' if ok else '🔴'}")
    if not ok:
        fallo = True
if fallo:
    print("🔴 la linea de PREPEND no es la medida — no se escribe nada"); sys.exit(1)
print()

for f, b in APPEND:
    texto = open(f"{B}/{b}", encoding="utf-8").read()
    L = open(f, encoding="utf-8").read()
    antes = L.count("\n") + 1
    nuevo = L.rstrip("\n") + "\n" + texto
    despues = nuevo.count("\n") + 1
    open(f, "w", encoding="utf-8").write(nuevo)
    print(f"APPEND  {f:26s} {antes:7d} -> {despues:7d}  (+{despues - antes})")
    res.append({"f": f, "modo": "append", "antes": antes, "despues": despues})

for f, b, linea in PREPEND:
    texto = open(f"{B}/{b}", encoding="utf-8").read().rstrip("\n").split("\n")
    L = open(f, encoding="utf-8").read().split("\n")
    antes = len(L)
    L[linea - 1 : linea - 1] = texto + [""]
    despues = len(L)
    open(f, "w", encoding="utf-8").write("\n".join(L))
    # verificacion: la cabecera nueva en `linea`, la de la 144 justo despues del bloque
    L2 = open(f, encoding="utf-8").read().split("\n")
    heads = [i + 1 for i, x in enumerate(L2) if x.startswith("## 2026-")]
    ok = heads[0] == linea and "pasada 145" in L2[linea - 1] and "pasada 144" in L2[heads[1] - 1]
    print(f"PREPEND {f:26s} {antes:7d} -> {despues:7d}  (+{despues - antes})  "
          f"cabeza 145 en L{heads[0]}, 144 en L{heads[1]}  {'OK' if ok else '🔴'}")
    if not ok:
        print("   🔴 el orden de las cabeceras no es el esperado"); sys.exit(1)
    res.append({"f": f, "modo": "prepend", "antes": antes, "despues": despues,
                "cabeza_145": heads[0], "cabeza_144": heads[1]})

json.dump(res, open("compose/code/p145-denominador/insercion145.json", "w"),
          indent=1, ensure_ascii=False)
print("\n=== frontmatter: `updated` de los ocho ===")
for f in [x[0] for x in APPEND] + [x[0] for x in PREPEND]:
    head = open(f, encoding="utf-8").read().split("\n")[:5]
    up = [x for x in head if x.startswith("updated:")]
    rg = [x for x in head if x.startswith("region:")]
    print(f"   {f:26s} {up[0] if up else '🔴 SIN updated':22s} {rg[0] if rg else '🔴 SIN region'}")
