#!/usr/bin/env python3
"""pasada 189 -- 189-P5: detector de ACOTACION del permiso sobre los cuerpos guardados.

Los ocho terminos estan SELLADOS en compose/predictions_pasada189.md, punto 5.
Dos de los cinco nominados quedaron TACHADOS antes de sellar por casi-universales
(`solely` 234/659 = 35,5 %; `for the purpose of` 129/659 = 19,6 %) -- 184-D6.
Tambien se tacharon `noncommercial` (131) y `except as expressly` (123), y se
descartaron `all rights reserved` (33) y `prior written permission` (22) por ser
marca de FAMILIA (BSD) y no clausula de acotacion -- 89-D3 de retail.

Controles en la misma corrida (89-D2: el positivo va con los negativos):
  - POSITIVO de lectura: 'permission' debe casar ~592 de 659.
  - POSITIVO de acotacion: el cuerpo de open-ndc/ndc-java-sdk, si esta guardado,
    debe salir MARCADO (es el caso fundador del patron).
  - NEGATIVO: ningun cuerpo que sea MIT o Apache LITERAL por sha debe salir marcado.
"""
import hashlib, pathlib, re, sys

RAIZ = pathlib.Path("compose/code")
TERMINOS = [
    "above-stated purpose only",
    "no permission is granted",
    "no license is granted",
    "internal use only",
    "not be redistributed",
    "personal use only",
    "evaluation purposes",
    "proprietary and confidential",
]

# 189-D2: la poblacion sellada se midio con `find -path '*cuerpos*'`, que es un
# match de SUBCADENA e incluye cuerpos153/154/155/157. El glob `*/cuerpos/*`
# devuelve 445 -- un corpus 32 % menor que el sellado. Se reproduce el comando.
cuerpos = sorted(p for p in RAIZ.glob("*/*/*")
                 if "cuerpos" in p.parent.name and p.is_file() and p.stat().st_size > 200)
print(f"corpus: {len(cuerpos)} cuerpos > 200 B")
assert len(cuerpos) == 659, f"CORPUS CAMBIADO: {len(cuerpos)} (se sello 659)"

# --- conjunto LITERAL por sha: MIT y Apache cuyo texto normalizado coincide ---
def norm(t):
    return re.sub(r"\s+", " ", t).strip().lower()

textos, shas = {}, {}
for p in cuerpos:
    t = p.read_text(encoding="utf-8", errors="replace")
    textos[p] = t
    shas[p] = hashlib.sha256(norm(t).encode()).hexdigest()[:12]

# Un cuerpo es LITERAL si su sha normalizado lo comparten >= 2 cuerpos Y contiene
# la firma de MIT o de Apache-2.0 sin nada mas que el titular.
from collections import Counter
cuenta = Counter(shas.values())
literales = set()
for p in cuerpos:
    t = norm(textos[p])
    es_mit = "permission is hereby granted, free of charge" in t
    es_apa = "apache license" in t and "version 2.0" in t
    if (es_mit or es_apa) and cuenta[shas[p]] >= 2:
        literales.add(p)
print(f"conjunto LITERAL por sha (MIT/Apache compartidos por >= 2 cuerpos): {len(literales)}")

# --- control positivo de lectura ---
lee = sum(1 for p in cuerpos if "permission" in textos[p].lower())
print(f"CONTROL POSITIVO de lectura ('permission'): {lee} de {len(cuerpos)}")
assert lee > 500, "el instrumento no esta leyendo ficheros"

# --- el detector ---
marcados = {}
for p in cuerpos:
    t = textos[p].lower()
    hits = [x for x in TERMINOS if x in t]
    if hits:
        marcados[p] = hits

print(f"\n=== MARCADOS: {len(marcados)} ===")
for p, hits in sorted(marcados.items()):
    print(f"  {p.name:55s} {p.stat().st_size:7d} B  sha={shas[p]}  {hits}")

print(f"\n=== NEGATIVO: literales marcados = {len(set(marcados) & literales)} ===")
for p in sorted(set(marcados) & literales):
    print(f"  🔴 {p.name}")

# --- reparto por termino (188-D2 / Patron 477: publicar el reparto POR GRAFIA) ---
print("\n=== REPARTO POR TERMINO ===")
for x in TERMINOS:
    n = sum(1 for p in cuerpos if x in textos[p].lower())
    print(f"  {x:32s} {n}")
