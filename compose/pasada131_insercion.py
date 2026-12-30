#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Higiene pasada 131: TEST DE MULTIPLICIDAD DE LINEAS, no `--numstat` (127-D8, 128-D6).

Prueba que CADA linea de la version anterior sigue presente con AL MENOS la misma
multiplicidad. Un `--numstat` de `N / 0` no prueba eso: una linea borrada y otra
anadida en el mismo sitio darian `1 / 1`, y 'N / 0' puede ocultar un reemplazo.
"""
import subprocess, collections, json, sys
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]
BASE = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
out = {}
ok_global = True
for fn in FICHEROS:
    antes = subprocess.run(["git", "show", "%s:%s" % (BASE, fn)],
                           capture_output=True, text=True).stdout.splitlines()
    despues = open(fn, encoding="utf-8").read().splitlines()
    ca, cd = collections.Counter(antes), collections.Counter(despues)
    faltan = {l: ca[l] - cd[l] for l in ca if cd[l] < ca[l]}
    # la unica linea que esta pasada PUEDE cambiar es el frontmatter `updated:`
    faltan = {l: n for l, n in faltan.items() if not l.startswith("updated:")}
    ok = not faltan
    ok_global = ok_global and ok
    out[fn] = {"lineas_antes": len(antes), "lineas_despues": len(despues),
               "delta": len(despues) - len(antes),
               "lineas_que_PERDIERON_multiplicidad": len(faltan),
               "ejemplos": list(faltan)[:3], "OK": ok}
out["_VEREDICTO"] = "CERO BORRADOS EN LOS OCHO" if ok_global else "🔴 HAY BORRADOS"
print(json.dumps(out, ensure_ascii=False, indent=1))
