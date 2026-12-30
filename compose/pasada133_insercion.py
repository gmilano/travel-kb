#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 (travel) — escribe los OCHO ficheros de contenido.

Convenciones MEDIDAS EN CODIGO para `travel` (no copiadas de `retail` ni de `media`):
  - APPEND al EOF: agents/top.md, repos/foundations.md, verticals/solutions.md,
                   compose/patterns.md, intel/market.md, intel/trends.md
  - PREPEND: agents/trending.md y repos/trending.md, en el ancla MEDIDA
    inmediatamente antes de escribir (`128-D3`), no en un numero fijo.

VERIFICACION: test de MULTIPLICIDAD DE LINEAS (`127-D8`, `128-D6`): ninguna linea
preexistente puede reducir su multiplicidad. `--numstat` solo NO basta.
"""
import collections, os, subprocess, sys, json

SCRATCH = "/tmp/claude-0/-home-user-globant-kb/5b0bac13-074a-5753-9081-5b9071c0ea31/scratchpad"
EOF_FILES = [
    ("agents/top.md",          f"{SCRATCH}/b_agents_top.md"),
    ("repos/foundations.md",   f"{SCRATCH}/b_repos_found.md"),
    ("verticals/solutions.md", f"{SCRATCH}/b_verticals.md"),
    ("compose/patterns.md",    f"{SCRATCH}/b_patterns.md"),
    ("intel/market.md",        f"{SCRATCH}/b_market.md"),
    ("intel/trends.md",        f"{SCRATCH}/b_trends.md"),
]
PREPEND_FILES = [
    ("agents/trending.md", f"{SCRATCH}/b_agents_trending.md"),
    ("repos/trending.md",  f"{SCRATCH}/b_repos_trending.md"),
]

def mult(path):
    c = collections.Counter()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            c[line.rstrip("\n")] += 1
    return c

def ancla(path):
    """Linea del primer '## ' — MEDIDA ahora, no supuesta (`128-D3`)."""
    with open(path, encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            if line.startswith("## "):
                return i
    raise SystemExit(f"{path}: sin ancla '## '")

antes = {}
for dest, _ in EOF_FILES + PREPEND_FILES:
    antes[dest] = mult(dest)

print("=== ANCLAS MEDIDAS INMEDIATAMENTE ANTES DE ESCRIBIR ===")
anclas = {}
for dest, _ in PREPEND_FILES:
    anclas[dest] = ancla(dest)
    print(f"  {dest:24s} ancla = linea {anclas[dest]}")

# --- APPEND al EOF
for dest, src in EOF_FILES:
    bloque = open(src, encoding="utf-8").read()
    with open(dest, "a", encoding="utf-8") as fh:
        if not bloque.startswith("\n"):
            fh.write("\n")
        fh.write(bloque.rstrip("\n") + "\n")
    print(f"  APPEND  {dest}")

# --- PREPEND en el ancla medida
for dest, src in PREPEND_FILES:
    bloque = open(src, encoding="utf-8").read().rstrip("\n") + "\n\n"
    lineas = open(dest, encoding="utf-8").readlines()
    k = anclas[dest] - 1
    lineas[k:k] = [bloque]
    open(dest, "w", encoding="utf-8").writelines(lineas)
    print(f"  PREPEND {dest} en linea {anclas[dest]}")

# --- VERIFICACION
print("\n=== TEST DE MULTIPLICIDAD DE LINEAS (no --numstat solo) ===")
fallo = False
for dest, _ in EOF_FILES + PREPEND_FILES:
    desp = mult(dest)
    perdidas = [l for l, n in antes[dest].items() if desp[l] < n]
    estado = "OK" if not perdidas else f"🔴 {len(perdidas)} LINEAS PERDIDAS"
    if perdidas:
        fallo = True
        for l in perdidas[:5]:
            print(f"      perdida: {l[:90]!r}")
    print(f"  {dest:24s} {estado}")
print("\nRESULTADO:", "🔴 HAY BORRADOS" if fallo else "✅ CERO BORRADOS EN LOS OCHO")
sys.exit(1 if fallo else 0)
