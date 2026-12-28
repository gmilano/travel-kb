#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 86 (travel): inserta los cuatro bloques regionales DENTRO
del bloque unico `## Opportunities by region`, uno al final de cada `### <Region>`,
DE ABAJO HACIA ARRIBA para que los numeros de linea de los bloques superiores no
se desplacen mientras se escribe.

Obligacion 13 (nueva 67, de 85-D4): UNA GUARDA DE IDEMPOTENCIA BUSCA LA CABECERA
  QUE SE ESCRIBE, NUNCA EL NOMBRE DE LA PASADA. Aqui la guarda busca exactamente
  `### Anadido pasada 86 (2026-12-28)` --el texto que este guion emite-- y no la
  cadena "pasada 86", que aparece en la prosa de la pasada 85 (cada pasada nombra
  a su sucesora) y daria un falso positivo de "ya insertado".
Obligacion "MIDE, NO HEREDES": las fronteras se miden con awk sobre el fichero
  vivo. El puntero de la 85 declaraba que LATAM terminaba en 14179 y la medicion
  da 14309 -- 130 lineas de desfase, porque la propia 85 inserto despues de medir.
"""
import re, sys, pathlib

MD = pathlib.Path("intel/market.md")
CAB = "### Añadido pasada 86 (2026-12-28)"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]

texto = MD.read_text(encoding="utf-8")
lineas = texto.splitlines(keepends=True)

# --- guarda de idempotencia: la CABECERA QUE SE ESCRIBE, no el nombre de la pasada
ya = texto.count(CAB)
menciones_nombre = len(re.findall(r'pasada 86', texto))
print(f"guarda: '{CAB}' aparece {ya} vez/veces")
print(f"        (la cadena 'pasada 86' aparece {menciones_nombre} veces -- "
      f"buscarla a ella seria un FALSO POSITIVO: la 85 nombra a su sucesora)")
if ya:
    print("YA INSERTADO: no se toca el fichero.")
    sys.exit(0)

# --- fronteras MEDIDAS sobre el fichero vivo, nunca heredadas
inicio_bloque = None
marcas = {}
fin_bloque = None
for i, l in enumerate(lineas):
    if l.startswith("## Opportunities by region"):
        inicio_bloque = i
    elif inicio_bloque is not None and re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l.strip() + ""):
        marcas[l.strip()[4:].strip()] = i
    elif inicio_bloque is not None and l.startswith("## ") and fin_bloque is None and i > inicio_bloque:
        fin_bloque = i
assert inicio_bloque is not None, "no se hallo el bloque unico de regiones"
assert fin_bloque is not None, "no se hallo el final del bloque de regiones"
faltan = [r for r in REGIONES if r not in marcas]
assert not faltan, f"faltan regiones en el bloque: {faltan}"

orden = sorted(((marcas[r], r) for r in REGIONES))
fronteras = {}
for k, (ln, r) in enumerate(orden):
    fin = orden[k + 1][0] if k + 1 < len(orden) else fin_bloque
    fronteras[r] = (ln + 1, fin)  # [primera linea de contenido, fin exclusivo)
print(f"\nfronteras MEDIDAS (bloque {inicio_bloque+1}..{fin_bloque}):")
for r in REGIONES:
    a, b = fronteras[r]
    print(f"  {r:<15} contenido {a+1}..{b}  ({b-a} lineas)")

# --- los cuatro bloques
BLOQUES = {r: pathlib.Path(f"compose/code/p86-padron-api/region_{r.replace(' ','_')}.md")
           .read_text(encoding="utf-8") for r in REGIONES}

# --- insercion DE ABAJO HACIA ARRIBA
for r in sorted(REGIONES, key=lambda x: -fronteras[x][1]):
    pos = fronteras[r][1]
    lineas.insert(pos, BLOQUES[r])
    print(f"  insertado {r} en la linea {pos+1}")

MD.write_text("".join(lineas), encoding="utf-8")

# --- verificacion posterior: la cabecera debe aparecer EXACTAMENTE 4 veces
nuevo = MD.read_text(encoding="utf-8")
n = nuevo.count(CAB)
print(f"\nverificacion: '{CAB}' aparece {n} vez/veces (esperado 4)")
if n != 4:
    print("*** ROJO: la insercion no cuadra.")
    sys.exit(1)
# y cada una debe caer DENTRO del bloque unico, no fuera
ls = nuevo.splitlines()
ini = next(i for i, l in enumerate(ls) if l.startswith("## Opportunities by region"))
fin = next(i for i, l in enumerate(ls) if i > ini and l.startswith("## ") )
# 86-D3: `in`, la MISMA prueba que el contador de arriba.
dentro = sum(1 for i, l in enumerate(ls) if CAB in l and ini < i < fin)
print(f"verificacion: {dentro} de {n} caen DENTRO del bloque unico (esperado 4)")
sys.exit(0 if dentro == 4 else 1)
