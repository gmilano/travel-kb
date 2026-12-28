#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion sobre CLONES LOCALES -- pasada 93 (travel).

Abre los cuerpos de los repositorios que la SERIE DE RUIDO #33 saco a la luz y
que las OCHO consultas obligadas NO devolvieron. Lee del CLON, no de la red.

OBLIGACIONES IMPLEMENTADAS:
Obligacion 101 (91): CINCO CANALES, no uno -- grafias en la raiz, `REUSE.toml`,
  `.reuse/dep5`, `LICENSES/<SPDX>.txt` e insignia/mencion del README.
Obligacion 109 (92, NUEVA): UNA SONDA DE CONCESION SONDEA TAMBIEN LA *HISTORIA*
  DEL CANAL. En `transitous` `REUSE.toml` es de 2025-02 y `.reuse/dep5` de
  2024-02: el canal nuevo OCULTA al viejo y fechar por el nuevo cuesta un anyo.
  Aqui cada concesion encontrada se FECHA por `git log --diff-filter=A`.
Obligacion  82: "no existe" se escribe NO EXISTE O ES PRIVADO.
Obligacion  98: una ausencia se publica CON SU CONTEO DE SONDAS.
Obligacion 102 (91, `91-D2`): una huella de bytes es identidad de FICHERO, no de
  LICENCIA. Aqui NO se publica ni una huella: se publican BYTES y FAMILIA LEIDA.
  (`92-D7`: esta KB tiene >1 funcion de huella en circulacion y ninguna fila dice
  cual uso, asi que una huella mas seria ruido.)
`retail` nominacion 2: castellano y portugues YA estan en FAMILIAS, heredados.

GRAFIAS, FAMILIAS, SOLO_TITULO, titulo_de(), familia() y FIXTURES se heredan
AL BYTE de `compose/pasada90_lector_concesion.py` (spliceadas por codigo, no
reescritas a mano -- obligacion de no reescribir lo heredado).
"""
import subprocess, sys, os, glob

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "license.txt",
           "license.md", "LICENCE", "LICENCE.md", "LICENCE.txt", "COPYING",
           "COPYING.txt", "LICENSE-MIT", "LICENSE-APACHE", "NOTICE",
           "LICENSE.rst", "LICENCA", "LICENCA.md", "LICENSE-EUPL",
           "eupl-1.2.txt", "LICENSE.EUPL"]
FAMILIAS = [
    ("Apache-2.0", ["apache license", "version 2.0, january 2004"]),
    ("MIT",        ["mit license", "permission is hereby granted, free of charge"]),
    ("MIT-sin-titulo", ["permission is hereby granted, free of charge"]),
    ("UPL-1.0",    ["universal permissive license"]),
    ("BSD-3",      ["redistributions of source code must retain", "neither the name of"]),
    ("BSD-2",      ["redistributions of source code must retain"]),
    ("CC0-1.0",    ["cc0 1.0 universal"]),
    ("CC-BY-4.0",  ["creative commons attribution 4.0"]),
    ("AGPL-3.0",   ["gnu affero general public license"]),
    ("GPL-3.0",    ["gnu general public license", "version 3"]),
    ("GPL-2.0",    ["gnu general public license", "version 2"]),
    ("LGPL-3.0",   ["gnu lesser general public license"]),
    ("MPL-2.0",    ["mozilla public license"]),
    ("OLFL-1.3",   ["open logistics foundation license"]),
    ("EUPL-1.2",   ["european union public licence"]),
    ("PROPIETARIO-es", ["todos los derechos reservados"]),
    ("GPL-es",     ["licencia publica general"]),
    ("GPL-pt",     ["licenca publica geral"]),
]
SOLO_TITULO = {"AGPL-3.0", "GPL-3.0", "GPL-2.0", "LGPL-3.0", "GPL-es", "GPL-pt"}

def titulo_de(texto):
    lineas = [l.strip() for l in texto.splitlines() if l.strip()]
    return " ".join(" ".join(lineas[:2]).lower().split())

def familia(texto):
    t = " ".join(texto.lower().split())
    titulo = titulo_de(texto)
    for nombre, marcas in FAMILIAS:
        campo = titulo if nombre in SOLO_TITULO else t
        if all(m in campo for m in marcas):
            return nombre
    return "DESCONOCIDA"


FIXTURES = [
 ("Apache-2.0", "Apache License\nVersion 2.0, January 2004\nhttp://www.apache.org/licenses/"),
 ("MIT", "MIT License\n\nCopyright (c) 2026 X\n\nPermission is hereby granted, free of charge, to any person"),
 ("MIT-sin-titulo", "Copyright 2026 X\n\nPermission is hereby granted, free of charge, to any person obtaining a copy"),
 ("UPL-1.0", "The Universal Permissive License (UPL), Version 1.0"),
 ("BSD-3", "Copyright (c) 2026 X. All rights reserved.\nRedistributions of source code must retain the above copyright notice.\nNeither the name of the copyright holder nor the names of its contributors"),
 ("BSD-2", "Copyright (c) 2026 X. All rights reserved.\nRedistributions of source code must retain the above copyright notice."),
 ("CC0-1.0", "CC0 1.0 Universal\n\nStatement of Purpose"),
 ("CC-BY-4.0", "Creative Commons Attribution 4.0 International Public License"),
 ("AGPL-3.0", "GNU AFFERO GENERAL PUBLIC LICENSE\nVersion 3, 19 November 2007"),
 ("GPL-3.0", "GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007\n\nclausula 13: Use with the GNU Affero General Public License."),
 # misma familia, forma REAL: la clausula 13 cae lejos del titulo. Dos formas de
 # la UNICA familia que ya produjo un defecto en esta flota (86-D2).
 ("GPL-3.0", "GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007\n\n" + "Preamble. " * 80 + "13. Use with the GNU Affero General Public License."),
 ("GPL-2.0", "GNU GENERAL PUBLIC LICENSE\nVersion 2, June 1991"),
 ("LGPL-3.0", "GNU LESSER GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007"),
 ("MPL-2.0", "Mozilla Public License Version 2.0"),
 ("OLFL-1.3", "Open Logistics Foundation License\nVersion 1.3"),
 ("EUPL-1.2", "EUROPEAN UNION PUBLIC LICENCE v. 1.2\nEUPL (c) the European Union 2007, 2016"),
 ("PROPIETARIO-es", "Software propietario. Todos los derechos reservados."),
 ("GPL-es", "Licencia Publica General de GNU, version 3"),
 ("GPL-pt", "Licenca Publica Geral GNU, versao 3"),
]

# --- canales 2-5 de la obligacion 101 ---------------------------------------
CANAL2 = ["REUSE.toml"]
CANAL3 = [".reuse/dep5"]

def sh(repo, *a):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

def fecha_alta(repo, ruta):
    """OBLIGACION 109: cuando APARECIO este canal. Sin esto se fecha el canal
    nuevo y se pierde un anyo, que es exactamente lo que midio la 92."""
    out = sh(repo, "log", "--diff-filter=A", "--format=%ad", "--date=short",
             "--", ruta)
    return (out or "").strip().splitlines()[-1] if (out or "").strip() else "?"

def autotest():
    print("=" * 104)
    print("AUTOTEST DE FAMILIAS (obligacion 70/83) -- antes de abrir un solo cuerpo")
    print("=" * 104)
    fallos = []
    for esperada, cuerpo in FIXTURES:
        got = familia(cuerpo)
        ok = got == esperada
        if not ok:
            fallos.append(f"{esperada}: familia() devolvio {got}")
        print(f"  {'OK ' if ok else 'FALLO'}  {esperada:<18} -> {got}")
    # ramas que costaron defectos en esta flota, re-probadas aqui
    extra = [
        ("cuerpo vacio => DESCONOCIDA, no excepcion", "", "DESCONOCIDA"),
        ("texto sin ninguna marca => DESCONOCIDA", "hola que tal", "DESCONOCIDA"),
        ("fichero de PARAMETROS de plantilla no es una concesion (retail 89)",
         "YEAR: 2026\nCOPYRIGHT HOLDER: X", "DESCONOCIDA"),
    ]
    for fam, cuerpo, esp in extra:
        got = familia(cuerpo); ok = got == esp
        if not ok: fallos.append(f"{fam}: {got}")
        print(f"  {'OK ' if ok else 'FALLO'}  {fam:<64} -> {got}")
    if fallos:
        for f in fallos: print("   FALLO:", f)
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S. ***"); sys.exit(1)
    print(f"  => {len(FIXTURES)+len(extra)} familias verdes. ESTRENADO.")
    print()

autotest()

BASE = os.environ.get("CLONES", "")
if not BASE:
    print("*** falta CLONES. ***"); sys.exit(1)

print("=" * 104)
print("LOS CINCO CANALES SOBRE CADA CLON (obligacion 101) + LA FECHA DEL CANAL (109)")
print("=" * 104)
for d in sorted(glob.glob(os.path.join(BASE, "*"))):
    if not os.path.isdir(os.path.join(d, ".git")):
        continue
    slug = open(os.path.join(d, ".slug")).read().strip()
    print(f"\n### {slug}")
    print(f"    commits={sh(d,'rev-list','--count','HEAD').strip()}  "
          f"primero={sh(d,'log','--format=%ad','--date=short').strip().splitlines()[-1]}  "
          f"ultimo={sh(d,'log','--format=%ad','--date=short').strip().splitlines()[0]}")
    sondas = 0
    hallado = []
    for g in GRAFIAS:                       # canal 1
        sondas += 1
        t = sh(d, "show", f"HEAD:{g}")
        if t is not None:
            hallado.append(("canal1:" + g, g, t))
    for g in CANAL2 + CANAL3:               # canales 2 y 3
        sondas += 1
        t = sh(d, "show", f"HEAD:{g}")
        if t is not None:
            hallado.append(("canal2/3:" + g, g, t))
    lics = [p for p in (sh(d, "ls-files") or "").splitlines()
            if p.upper().startswith("LICENSES/")]      # canal 4
    sondas += 1
    for p in lics:
        hallado.append(("canal4:" + p, p, sh(d, "show", f"HEAD:{p}") or ""))
    sondas += 1                              # canal 5
    readme = sh(d, "show", "HEAD:README.md") or ""
    mencion = [l.strip() for l in readme.splitlines()
               if "licen" in l.lower() or "LICENSE" in l][:3]
    if not hallado:
        print(f"    SIN CONCESION en {sondas} sondas (5 canales). "
              f"NO EXISTE O ES PRIVADA una concesion en este repositorio.")
    for etiqueta, ruta, texto in hallado:
        print(f"    {etiqueta:<34} {len(texto.encode()):>7} B  "
              f"familia={familia(texto):<16} alta={fecha_alta(d, ruta)}")
    print(f"    canal5 (README, {len(readme.encode())} B): "
          f"{(mencion[0][:86] if mencion else 'ninguna mencion de licencia')}")
    print(f"    sondas totales: {sondas}")
