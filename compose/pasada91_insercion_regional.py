#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insertador regional -- pasada 91 (travel).

Obligacion 85 (`88-D4`): LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL INSERTADOR,
EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. Nunca se hereda del puntero: el
puntero se usa para COMPARAR y se declara el desfase.

Obligacion 12/14: la guarda de idempotencia busca LA CABECERA QUE SE ESCRIBE.

Las cuatro regiones viven DENTRO del bloque unico `## Opportunities by region`,
una `### Anyadido pasada 91 (2026-12-28) -- <Region>: ...` al final de cada
`### <Region>`. Se inserta DE ABAJO HACIA ARRIBA para que los numeros de linea
de las regiones de arriba sigan siendo validos mientras se escribe.
"""
import re, sys

RUTA = "intel/market.md"
FECHA = "2026-12-28"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

texto = open(RUTA, encoding="utf-8").read()
lineas = texto.split("\n")

# --- obligacion 85: medir las fronteras AQUI, en el fichero vivo ------------
front = {}
for i, l in enumerate(lineas):
    for r in REGIONES:
        if l.strip() == f"### {r}":
            front.setdefault(r, i + 1)
fin_bloque = next((i + 1 for i, l in enumerate(lineas)
                   if l.startswith("## Posicionamiento Globant")), len(lineas))
HEREDADO = {"North America": 562, "EMEA": 3716, "APAC": 7674, "LATAM": 11232}
print("=" * 90)
print("OBLIGACION 85 -- FRONTERAS MEDIDAS EN EL FICHERO VIVO, DENTRO DEL INSERTADOR")
print("=" * 90)
for r in REGIONES:
    d = front[r] - HEREDADO[r]
    print(f"  ### {r:<16} vivo {front[r]:>6}   puntero de la 90 {HEREDADO[r]:>6}   desfase {d:+d}")
print(f"  ## Posicionamiento Globant   vivo {fin_bloque:>6}   puntero 15058   "
      f"desfase {fin_bloque-15058:+d}")
print(f"  TOTAL de lineas vivo: {len(lineas):,}   puntero de la 90: 19.940   "
      f"desfase {len(lineas)-19940:+d}")

# limite de cada bloque regional = la frontera de la region SIGUIENTE
limites = {}
orden = sorted(REGIONES, key=lambda r: front[r])
for k, r in enumerate(orden):
    limites[r] = front[orden[k + 1]] - 1 if k + 1 < len(orden) else fin_bloque - 1

BLOQUES = {}
for r in REGIONES:
    BLOQUES[r] = open(f"/tmp/claude-0/-home-user-globant-kb/"
                      f"85c4be9a-2e0b-51be-9e79-abc0f61c22e2/scratchpad/"
                      f"mkt91_{r.replace(' ', '_')}.md", encoding="utf-8").read().rstrip("\n")

# --- guarda de idempotencia -------------------------------------------------
print()
print("=" * 90)
print("OBLIGACION 12/14 -- GUARDA DE IDEMPOTENCIA: LA CABECERA QUE SE ESCRIBE")
print("=" * 90)
for r in REGIONES:
    cab = [l for l in BLOQUES[r].split("\n") if l.startswith("### ")][0]
    n = sum(1 for l in lineas if l.strip() == cab.strip())
    print(f"  {r:<16} la cabecera aparece {n} vez/veces antes de escribir")
    if n:
        print("  *** YA ESCRITO: no se reinserta. ***")
        sys.exit(2)

# --- insercion DE ABAJO HACIA ARRIBA ---------------------------------------
print()
print("=" * 90)
print("INSERCION DE ABAJO HACIA ARRIBA (para no invalidar las lineas de arriba)")
print("=" * 90)
for r in sorted(REGIONES, key=lambda r: -front[r]):
    pos = limites[r]                      # final del bloque de esa region
    while pos > front[r] and lineas[pos - 1].strip() == "":
        pos -= 1                          # pegar al ultimo contenido real
    print(f"  {r:<16} insertando {len(BLOQUES[r].splitlines()):>3} lineas en la posicion {pos}")
    lineas[pos:pos] = [""] + BLOQUES[r].split("\n")

open(RUTA, "w", encoding="utf-8").write("\n".join(lineas))
print(f"\n  {RUTA}: {len(texto.split(chr(10))):,} -> {len(lineas):,} lineas")

# --- re-medicion DESPUES de escribir ---------------------------------------
l2 = open(RUTA, encoding="utf-8").read().split("\n")
print()
print("FRONTERAS TRAS LA INSERCION (se vuelven a medir, no se calculan):")
for r in REGIONES:
    n = next(i + 1 for i, l in enumerate(l2) if l.strip() == f"### {r}")
    print(f"  ### {r:<16} {n:>6}")
for r in REGIONES:
    cab = [l for l in BLOQUES[r].split("\n") if l.startswith("### ")][0]
    n = next(i + 1 for i, l in enumerate(l2) if l.strip() == cab.strip())
    print(f"  cabecera 91 de {r:<16} {n:>6}")
print(f"  ## Posicionamiento Globant   "
      f"{next(i+1 for i,l in enumerate(l2) if l.startswith('## Posicionamiento Globant')):>6}")
print(f"  TOTAL {len(l2):,}")
