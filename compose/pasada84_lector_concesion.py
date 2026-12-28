#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion — pasada 84 (travel).

Lee el FICHERO DE CONCESION, no la insignia de GitHub. El campo `license` de la
API es una ASERCION DE TERCERO: `retail` 89 la midio mal en 2 de 11 filas, las
dos en direccion PERMISIVA.

Obligacion 3 (nueva 54, del rojo de la pasada 83): UN LECTOR DE CONCESION DEBE
DISTINGUIR "NO ENCONTRADO" DE "NO PERMITIDO". Aqui se separan en codigo:
  - 404        -> NO ENCONTRADO en esa ruta (se sigue probando)
  - 403/401    -> NO PERMITIDO (el entorno lo prohibe; NO es ausencia)
  - 200        -> leido, y se huellea
Obligacion 9 / 89-D9 de retail: se barren MUCHAS grafias y DOS ramas. Cuatro
grafias no son evidencia de ausencia: `LICENCE` (britanica) y `COPYING` ya
costaron dos falsos negativos en esta flota.
"""
import hashlib, subprocess, sys

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "license.txt",
           "license.md", "LICENCE", "LICENCE.md", "LICENCE.txt", "COPYING",
           "COPYING.txt", "LICENSE-MIT", "LICENSE.APACHE2", "NOTICE",
           "LICENSE-2.0.txt"]
RAMAS = ["main", "master"]

REPOS = [
    "IATA-Cargo/ONE-Record", "IATA-Cargo/one-record-server-java",
    "riege/one-record-converter", "riege/one-record-ontologymodel",
    "ddoeppner/awesome-one-record", "ddoeppner/one-record-server-first-steps",
    "zabidok/php-onerecord-entities", "CAUC-ONERecord-Laboratory/AWBPage-ONERecord",
    "kontratek/depos", "anyifang/e-AWBLM", "muneeb-io/skycargo-oss",
    "digital-cargo/good-practice-shipment-tracking",
    "spadrona/airport_ground_handling_dataset", "jcyn2004/airline-turnaround",
    "Aircraft-Turnaround-Operations-Manager/aircraft-turnaround-docs",
    "lucasfernandezchamp/Luna",
    # controles inventados: deben salir NO ENCONTRADO en las 15x2
    "zzz-noexiste/control-inventado-84",
]

FAMILIAS = [
    ("Apache-2.0", ["apache license", "version 2.0, january 2004"]),
    ("MIT",        ["mit license", "permission is hereby granted, free of charge"]),
    ("UPL-1.0",    ["universal permissive license"]),
    ("BSD-3",      ["redistributions of source code must retain",
                    "neither the name of"]),
    ("BSD-2",      ["redistributions of source code must retain"]),
    ("CC0-1.0",    ["cc0 1.0 universal"]),
    ("CC-BY-4.0",  ["creative commons attribution 4.0"]),
    ("AGPL-3.0",   ["gnu affero general public license"]),
    ("GPL-3.0",    ["gnu general public license", "version 3"]),
    ("GPL-2.0",    ["gnu general public license", "version 2"]),
    ("LGPL-3.0",   ["gnu lesser general public license"]),
    ("MPL-2.0",    ["mozilla public license"]),
    ("OLFL-1.3",   ["open logistics foundation license"]),
    # castellano y portugues -- nominacion 2 de retail 89, aplicada aqui
    ("PROPIETARIO-es", ["todos los derechos reservados", "propietario"]),
    ("GPL-es",     ["licencia publica general"]),
    ("GPL-pt",     ["licenca publica geral"]),
]

def fetch(url):
    """devuelve (codigo, cuerpo). `curl -sI` es 403 en esta flota (16 pasadas):
    se usa -o /dev/null -w para el codigo y una segunda llamada para el cuerpo."""
    p = subprocess.run(["curl", "-s", "-w", "\n%{http_code}", url],
                       capture_output=True, text=True, timeout=40)
    out = p.stdout.rsplit("\n", 1)
    if len(out) != 2:
        return (0, "")
    return (int(out[1]) if out[1].strip().isdigit() else 0, out[0])

def familia(texto):
    t = " ".join(texto.lower().split())
    hits = [n for n, marks in FAMILIAS if all(m in t for m in marks)]
    return hits[0] if hits else "DESCONOCIDA"

print(f"{'repo':<52}{'grafia':<14}{'familia':<14}{'bytes':>7}  huella")
print("-" * 104)
resumen = []
for slug in REPOS:
    hallado = None
    no_permitido = 0
    probados = 0
    for rama in RAMAS:
        for g in GRAFIAS:
            probados += 1
            code, body = fetch(f"https://raw.githubusercontent.com/{slug}/{rama}/{g}")
            if code == 200 and body.strip():
                hallado = (g, rama, body)
                break
            if code in (401, 403):
                no_permitido += 1
        if hallado:
            break
    if hallado:
        g, rama, body = hallado
        b = len(body.encode())
        fam = familia(body)
        # huella normalizada: se colapsa el espacio para que el corte no la mueva
        norm = " ".join(body.lower().split()).encode()
        hp = hashlib.sha256(norm).hexdigest()[:12]
        print(f"{slug:<52}{g+'@'+rama:<14}{fam:<14}{b:>7}  {hp}")
        resumen.append((slug, fam, b, hp))
    else:
        estado = ("NO PERMITIDO" if no_permitido else "NO ENCONTRADO")
        print(f"{slug:<52}{'-':<14}{estado:<14}{'-':>7}  "
              f"({probados} rutas probadas, {no_permitido} prohibidas)")
        resumen.append((slug, estado, 0, "-"))

print("-" * 104)
print("\nHUELLAS AGRUPADAS (obligacion 2 / 82-L2: la constante se publica como")
print("huella normalizada con su n, nunca como rango de bytes):")
import collections
g = collections.defaultdict(list)
for slug, fam, b, hp in resumen:
    if hp != "-":
        g[(fam, hp)].append((slug, b))
for (fam, hp), miembros in sorted(g.items(), key=lambda x: -len(x[1])):
    bs = sorted({b for _, b in miembros})
    print(f"  {fam:<14} huella {hp}  n={len(miembros)}  bytes={bs}")
    for slug, b in miembros:
        print(f"      {slug} ({b} B)")
