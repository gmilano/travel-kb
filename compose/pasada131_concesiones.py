#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada131 (travel): resuelve la RAMA por defecto y LEE la concesion del fichero.

`Receta P123-2`: resolver la rama con `ls-remote --symref` ANTES de leer.
`89-D9` (retail), heredado: un barrido de 4 grafias no es evidencia de ausencia.
"""
import json, subprocess, sys, importlib.util

spec = importlib.util.spec_from_file_location("lector", "compose/lector_concesion_v4.py")
lector = importlib.util.module_from_spec(spec); spec.loader.exec_module(lector)

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
           "LICENCE.txt", "COPYING", "COPYING.txt", "LICENSE-MIT", "LICENSE-APACHE",
           "license", "license.md", "license.txt", "MIT-LICENSE", "UNLICENSE"]

def rama(slug):
    r = subprocess.run(["git", "ls-remote", "--symref",
                        "https://github.com/%s" % slug, "HEAD"],
                       capture_output=True, text=True, timeout=60)
    for l in r.stdout.splitlines():
        if l.startswith("ref:"):
            return l.split()[1].rsplit("/", 1)[-1]
    return None

out = {}
for slug in sys.argv[1:]:
    b = rama(slug)
    if b is None:
        out[slug] = {"RAMA": None, "nota": "ls-remote sin symref (130-D5: inexistente y privado dan la misma senal)"}
        continue
    hit = {}
    for g in GRAFIAS:
        cuerpo, code = lector.raw(slug, b, g)
        if code == "200" and cuerpo.strip():
            hit[g] = dict(lector.analiza(cuerpo), http=code)
    out[slug] = {"RAMA": b, "grafias_probadas": len(GRAFIAS),
                 "grafias_servidas": list(hit), "ficheros": hit}
print(json.dumps(out, ensure_ascii=False, indent=1))
