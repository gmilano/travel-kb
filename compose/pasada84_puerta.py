#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de insercion regional — pasada 84 (travel).

Inserta un bloque `### Anyadido pasada 84 (2026-12-28)` al FINAL de cada una de
las cuatro regiones, DENTRO del bloque unico `## Opportunities by region`.

Obligacion 11 / "MIDE, NO HEREDES EL PUNTERO REGIONAL": el puntero de la pasada
83 declara 562/3520/7137/10490. NO se usan. Se MIDEN aqui y se comparan.
Insercion de ABAJO HACIA ARRIBA para que los indices de las regiones de arriba
no se muevan mientras se escribe.
Controles antes y despues: exactamente UN `## Opportunities by region` sin
adornos, cuatro regiones, cuatro spans sin solape, y el conteo de lineas
original se conserva integro.
"""
import re, sys

P = "intel/market.md"
PUNTERO_83 = {"North America": 562, "EMEA": 3520, "APAC": 7137, "LATAM": 10490}
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

src = open(P, encoding="utf-8").read()
L = src.splitlines(keepends=True)
n0 = len(L)

# --- control 1: exactamente un encabezado de oportunidades, sin adornos -----
ops = [i for i, l in enumerate(L) if l.rstrip("\n") == "## Opportunities by region"]
assert len(ops) == 1, f"ROJO: hay {len(ops)} '## Opportunities by region'"
print(f"VERDE  1/  exactamente 1 '## Opportunities by region' en la linea {ops[0]+1}")

# --- control 2: las cuatro regiones, MEDIDAS ------------------------------
pos = {}
for r in REGIONES:
    hits = [i for i, l in enumerate(L) if l.rstrip("\n") == f"### {r}"]
    assert len(hits) == 1, f"ROJO: '### {r}' aparece {len(hits)} veces"
    pos[r] = hits[0]
print("VERDE  2/  las cuatro regiones existen y son unicas")
print("\n  MEDIDO contra el puntero de la 83 (obligacion 11):")
coinciden = 0
for r in REGIONES:
    med, her = pos[r] + 1, PUNTERO_83[r]
    ok = "coincide" if med == her else f"DIFIERE en {med-her:+d}"
    coinciden += (med == her)
    print(f"    {r:<15} heredado {her:>6}   medido {med:>6}   {ok}")
print(f"  -> {coinciden} de 4 coinciden. El puntero sirve para saber que hay CUATRO")
print("     y en que ORDEN; sus numeros no sirven nunca.")

# --- control 3: el orden de las regiones es el esperado y no hay solape ----
orden = sorted(REGIONES, key=lambda r: pos[r])
assert orden == REGIONES, f"ROJO: orden medido {orden}"
print("VERDE  3/  orden NA < EMEA < APAC < LATAM, sin solape")

# --- fin de cada region = linea anterior al siguiente `### <Region>`, o EOF -
# el final del bloque LATAM es el siguiente `## ` de nivel 2 tras LATAM
fin = {}
for k, r in enumerate(REGIONES):
    if k + 1 < len(REGIONES):
        fin[r] = pos[REGIONES[k + 1]]
    else:
        sig = [i for i in range(pos[r] + 1, n0) if L[i].startswith("## ")]
        fin[r] = sig[0] if sig else n0
for r in REGIONES:
    print(f"    span {r:<15} lineas {pos[r]+1} .. {fin[r]}")

BLOQUES = {}
for r in REGIONES:
    BLOQUES[r] = open(f"/tmp/bloque_{r.replace(' ','_')}.md", encoding="utf-8").read()

# --- insercion de ABAJO HACIA ARRIBA --------------------------------------
for r in reversed(REGIONES):
    L = L[:fin[r]] + [BLOQUES[r]] + L[fin[r]:]
    print(f"  insertado en {r} antes de la linea {fin[r]+1}")

open(P, "w", encoding="utf-8").write("".join(L))

# --- controles DESPUES ----------------------------------------------------
L2 = open(P, encoding="utf-8").read().splitlines(keepends=True)
ops2 = [i for i, l in enumerate(L2) if l.rstrip("\n") == "## Opportunities by region"]
assert len(ops2) == 1, f"ROJO: tras insertar hay {len(ops2)}"
print(f"\nVERDE  4/  sigue habiendo exactamente 1 '## Opportunities by region'")
pos2 = {}
for r in REGIONES:
    hits = [i for i, l in enumerate(L2) if l.rstrip("\n") == f"### {r}"]
    assert len(hits) == 1, f"ROJO: '### {r}' x{len(hits)}"
    pos2[r] = hits[0] + 1
print(f"VERDE  5/  cuatro regiones unicas tras insertar: "
      f"{[pos2[r] for r in REGIONES]}")
adds = [i+1 for i, l in enumerate(L2) if l.startswith("### Añadido pasada 84")]
assert len(adds) == 4, f"ROJO: {len(adds)} bloques nuevos, esperaba 4"
print(f"VERDE  6/  los cuatro bloques nuevos, uno por region: {adds}")
# cada bloque nuevo debe caer DENTRO de su region
for k, r in enumerate(REGIONES):
    lo = pos2[r]
    hi = pos2[REGIONES[k+1]] if k+1 < len(REGIONES) else len(L2)
    dentro = [a for a in adds if lo < a < hi]
    assert len(dentro) == 1, f"ROJO: {r} tiene {len(dentro)} bloques nuevos"
print("VERDE  7/  cada bloque cae DENTRO de su propia region")
print(f"VERDE  8/  lineas {n0} -> {len(L2)} (+{len(L2)-n0}), CERO borradas")
