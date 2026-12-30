#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`130-P5` -- CANDIDATOS NUEVOS, LEYENDO EL FICHERO DE CONCESION.

Canal: `git ls-remote` (existencia y ramas) + `raw.githubusercontent.com`
(unico canal que sirve la concesion). NO el badge, NO el campo `license` de la
API, NO la prosa del README (`128-D4`).

🔴 `130-D3`: la lista de grafias NO es una enumeracion del directorio
`LICENSES/`. Se amplia con las 11 que el clon de `transitous` demostro que
existen, y aun asi SIGUE siendo una lista, no un `ls`.
"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lector_concesion_v4 import analiza, autotest, raw   # noqa: E402

CAND = [
 "letsfg/LetsFG", "Spoofkapoof/travel-mcp-server", "virajmishra1/wander-agent",
 "danatoku/travelcrm-suite", "RajveerSingh-24/ai_travel_agent",
 "carlyrichmond/context-engineering-ai-agent", "TelivityAI/otaip",
 "Shubhamsaboo/awesome-llm-apps", "browser-use/browser-use",
 "All-Hands-AI/OpenHands", "mcp-server-airbnb/mcp-server-airbnb",
 "openbnb-org/mcp-server-airbnb",
]

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
           "COPYING", "COPYING.md", "LICENSE-MIT", "license", "license.txt",
           "UNLICENSE", "REUSE.toml", ".reuse/dep5",
           "LICENSES/MIT.txt", "LICENSES/Apache-2.0.txt",
           "LICENSES/CC0-1.0.txt", "LICENSES/AGPL-3.0-only.txt",
           "LICENSES/AGPL-3.0-or-later.txt", "LICENSES/BSD-2-Clause.txt"]


def ramas(slug):
    try:
        r = subprocess.run(["git", "ls-remote", "--heads",
                            "https://github.com/%s" % slug],
                           capture_output=True, text=True, timeout=90)
    except subprocess.TimeoutExpired:
        return None, "TIMEOUT"
    if r.returncode != 0:
        return None, (r.stderr.strip().splitlines() or ["?"])[-1][:140]
    return [l.split("refs/heads/")[-1]
            for l in r.stdout.strip().splitlines() if l.strip()], None


def uno(slug):
    e = {"slug": slug}
    bs, err = ramas(slug)
    if bs is None:
        return dict(e, estado="LS_REMOTE_FALLA", detalle=err)
    if not bs:
        return dict(e, estado="SIN_RAMAS")
    e["n_ramas"] = len(bs)
    pref = [b for b in ("main", "master") if b in bs] or bs[:1]
    e["ramas_probadas"] = pref
    hall = []
    for rama in pref:
        for g in GRAFIAS:
            cuerpo, code = raw(slug, rama, g)
            if cuerpo is not None:
                h = analiza(cuerpo)
                h["ruta"] = "%s@%s" % (g, rama)
                hall.append(h)
        if hall:
            break
    e["hallazgos"] = hall
    e["estado"] = "CONCEDE" if any(h["CONCEDE"] for h in hall) else (
        "FICHERO_SIN_VERBO" if hall else "SIN_FICHERO_EN_%d_GRAFIAS" % len(GRAFIAS))
    return e


if __name__ == "__main__":
    if not autotest():
        sys.exit("🔴 controles del lector no pasan -- no se publica nada")
    print()
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(uno, CAND))
    conceden = [r for r in res if r.get("estado") == "CONCEDE"]
    out = {"candidatos": len(res), "n_CONCEDEN": len(conceden),
           "BAR_130_P5": ">= 6 filas nuevas con concesion LEIDA del fichero",
           "VEREDICTO": "ACIERTO" if len(conceden) >= 6 else "REFUTADA",
           "resultados": res}
    print(json.dumps(out, ensure_ascii=False, indent=1))
