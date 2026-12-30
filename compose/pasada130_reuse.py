#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`130-P2` -- BARRIDO DEL CANAL REUSE SOBRE TODA LA POBLACION DE AUSENCIA.

Nominacion 2 de la 129. `129-P3` encontro la concesion de una base RECOMENDADA
en `REUSE.toml`, una ruta que 6 grafias no miraban. Pregunta: de los
repositorios que esta KB publica con celda de AUSENCIA, cuantos conceden por
REUSE?

Canal: `raw.githubusercontent.com` unicamente. 🔴 `public-transport/transitous`
esta YA DECLARADO por la 129 y NO cuenta para el bar.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lector_concesion_v4 import analiza, autotest   # noqa: E402

YA_DECLARADO = {"public-transport/transitous"}

RUTAS = ["REUSE.toml", ".reuse/dep5",
         "LICENSES/CC0-1.0.txt", "LICENSES/MIT.txt",
         "LICENSES/Apache-2.0.txt", "LICENSES/AGPL-3.0-only.txt"]
RAMAS = ["main", "master"]


def get(slug, rama, ruta):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, ruta)
    try:
        r = subprocess.run(["curl", "-s", "-m", "25", "-w", "\n%{http_code}", url],
                           capture_output=True, text=True, timeout=40)
    except subprocess.TimeoutExpired:
        return None, "TIMEOUT"
    p = r.stdout.rsplit("\n", 1)
    if len(p) != 2:
        return None, "SIN_RESPUESTA"
    return (p[0], "200") if p[1].strip() == "200" else (None, p[1].strip())


def una(slug):
    e = {"slug": slug, "hallazgos": [], "probadas": 0, "codigos": {}}
    for rama in RAMAS:
        for ruta in RUTAS:
            cuerpo, code = get(slug, rama, ruta)
            e["probadas"] += 1
            e["codigos"][code] = e["codigos"].get(code, 0) + 1
            if cuerpo is not None:
                # `analiza()` ya devuelve `bytes`: pasarlo otra vez es un
                # TypeError. Se construye el dict y luego se etiqueta la ruta.
                h = analiza(cuerpo)
                h["ruta"] = "%s@%s" % (ruta, rama)
                e["hallazgos"].append(h)
        if e["hallazgos"]:
            break          # una rama con hallazgo basta; no se gasta la otra
    e["CONCEDE_POR_REUSE"] = bool(e["hallazgos"])
    return e


if __name__ == "__main__":
    if not autotest():
        sys.exit("🔴 controles del lector no pasan")
    print()
    pob = json.load(open(os.path.join(HERE, "pasada130_poblacion.json")))
    slugs = [s for s in pob["POBLACION"] if s != "GPL/LGPL"]
    with ThreadPoolExecutor(max_workers=12) as ex:
        res = list(ex.map(una, slugs))
    hit = [r for r in res if r["CONCEDE_POR_REUSE"]]
    nuevos = [r for r in hit if r["slug"] not in YA_DECLARADO]
    out = {
     "barridos": len(res), "peticiones": sum(r["probadas"] for r in res),
     "rutas_por_repo": RUTAS, "ramas": RAMAS,
     "CON_ARTEFACTO_REUSE": sorted(r["slug"] for r in hit),
     "NUEVOS_sin_contar_transitous": sorted(r["slug"] for r in nuevos),
     "n_NUEVOS": len(nuevos),
     "BAR_130_P2": ">= 2 repositorios nuevos con artefacto REUSE servido en 200",
     "VEREDICTO": "ACIERTO" if len(nuevos) >= 2 else "REFUTADA",
     "detalle_hallazgos": [r for r in res if r["hallazgos"]],
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))
