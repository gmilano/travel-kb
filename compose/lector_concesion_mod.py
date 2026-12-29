#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion -- pasada 116 (travel).

Lee la concesion DEL FICHERO, en 52 rutas (26 nombres x 2 ramas). Nunca del badge
ni del campo license de la API (Patron 173; 115: 2 de 11 discrepancias, las dos
RESTRICTIVAS).

89-D9 / 114: una sonda de 4 nombres NO es evidencia de ausencia. La ortografia
BRITANICA (LICENCE) y COPYING han aparecido en repos reales de esta KB.
114: el fichero con el NOMBRE PERMISIVO puede ser el SECUNDARIO -> se devuelven
TODOS los ficheros hallados, no el primero.
"""
import subprocess, sys, json, re

NOMBRES = ["LICENSE","LICENSE.md","LICENSE.txt","LICENSE.rst","LICENCE","LICENCE.md",
           "LICENCE.txt","license","license.md","license.txt","licence","licence.md",
           "licence.txt","COPYING","COPYING.txt","COPYING.md","COPYRIGHT","NOTICE",
           "LICENSE-MIT","LICENSE-APACHE","MIT-LICENSE","MIT-LICENSE.txt",
           "LICENSE.code","docs/LICENSE","LICENSE.APACHE2","UNLICENSE"]
RAMAS = ["main","master"]

FAMILIAS = [
 ("CC-BY-SA-4.0", [r'Attribution-ShareAlike 4\.0 International']),
 ("CC-BY-4.0",    [r'Attribution 4\.0 International']),
 ("CC0",          [r'CC0 1\.0 Universal']),
 ("ODbL",         [r'Open Database License']),
 ("Apache-2.0", [r'Licensed under the Apache License, Version 2\.0']),
 ("Apache-2.0", [r'Apache License', r'Version 2\.0, January 2004']),
 ("Apache-2.0", [r'licensed under the Apache 2 license']),
 ("MIT",        [r'Permission is hereby granted, free of charge']),
 ("ISC",        [r'Permission to use, copy, modify, and/or distribute this software']),
 ("BSD-3",      [r'Redistributions in binary form', r'name of the copyright holder']),
 ("BSD-2",      [r'Redistributions in binary form']),
 ("MPL-2.0",    [r'Mozilla Public License']),
 ("AGPL-3.0",   [r'GNU AFFERO GENERAL PUBLIC LICENSE']),
 ("GPL-3.0",    [r'GNU GENERAL PUBLIC LICENSE', r'Version 3']),
 ("GPL-2.0",    [r'GNU GENERAL PUBLIC LICENSE', r'Version 2']),
 ("LGPL",       [r'GNU LESSER GENERAL PUBLIC LICENSE']),
 ("EUPL",       [r'EUROPEAN UNION PUBLIC LICENCE']),
 ("Unlicense",  [r'This is free and unencumbered software released into the public domain']),
 ("Prosperity", [r'Prosperity Public License']),
 ("BUSL",       [r'Business Source License']),
 ("Elastic",    [r'Elastic License']),
]
# control: estas frases NO conceden
NO_CONCEDE = [r'All rights reserved\.?\s*$', r'Proprietary', r'COPYRIGHT HOLDER', r'YEAR:']

def familia(txt):
    t = txt[:8000]
    for nom, pats in FAMILIAS:
        if all(re.search(p, t, re.I) for p in pats):
            return nom
    return None

def leer(slug):
    hallados = []
    for rama in RAMAS:
        for n in NOMBRES:
            url = f"https://raw.githubusercontent.com/{slug}/{rama}/{n}"
            r = subprocess.run(["curl","-s","-m","12","-w","\n%{http_code}",url],
                               capture_output=True, text=True)
            out = r.stdout.rsplit("\n",1)
            if len(out) != 2: continue
            cuerpo, code = out[0], out[1].strip()
            if code != "200" or len(cuerpo.strip()) < 20:
                continue
            hallados.append({"ruta": f"{rama}/{n}", "bytes": len(cuerpo.encode()),
                             "familia": familia(cuerpo),
                             "primera_linea": cuerpo.strip().splitlines()[0][:90]})
    return hallados

if __name__ == "__main__":
    res = {}
    for slug in sys.argv[1:]:
        h = leer(slug)
        res[slug] = {"ficheros": h, "n_ficheros": len(h),
                     "familias": sorted({x["familia"] for x in h if x["familia"]}),
                     "sin_concesion_en_52_rutas": len(h) == 0}
    print(json.dumps(res, ensure_ascii=False, indent=1))
