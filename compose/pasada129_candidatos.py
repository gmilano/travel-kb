#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 129 (travel) -- `129-P5`: candidatos nuevos, LEYENDO el fichero.

Canal: `git ls-remote` (existencia y ramas) + `raw.githubusercontent.com`
(unico canal que sirve la concesion). NO el badge, NO el campo `license` de
la API, NO la prosa del README (`128-D4`).

🔑 La leccion de `129-P3` se aplica AQUI MISMO: el barrido incluye el canal
REUSE (`REUSE.toml` + `LICENSES/*`), que es donde `transitous` concedia y
donde 6 grafias no miraban.
"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "lector_concesion_v4.py"))
lector = importlib.util.module_from_spec(spec); spec.loader.exec_module(lector)

if not lector.autotest():
    sys.exit("🔴 los controles del lector no pasan -- no se publica nada")
print()

CAND = ["agoda-com/api-agent", "alibaba-flyai/flyai-skill",
        "zero-to-mastery/travel-guide", "Danceiny/gotry",
        "michaelpersonal/trip-optimizer", "Trunks820/Yuntu",
        "JourniOne-ai/JourniOne-Planning-Skills",
        "Fieldy76/Agentic-Travel-Planner", "MikkoParkkola/trvl",
        "krayin/laravel-crm", "hcengineering/platform", "apache/ofbiz"]

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
           "COPYING", "COPYING.md", "LICENSE-MIT", "license",
           "REUSE.toml", "LICENSES/CC0-1.0.txt", "LICENSES/MIT.txt",
           "LICENSES/Apache-2.0.txt", "LICENSES/AGPL-3.0-only.txt", "UNLICENSE"]

def ramas(slug):
    r = subprocess.run(["git", "ls-remote", "--heads",
                        "https://github.com/%s" % slug],
                       capture_output=True, text=True, timeout=90)
    if r.returncode != 0:
        return None, (r.stderr.strip().splitlines() or ["?"])[-1][:120]
    bs = [l.split("refs/heads/")[-1] for l in r.stdout.strip().splitlines() if l.strip()]
    return bs, None

out = []
for slug in CAND:
    bs, err = ramas(slug)
    e = {"slug": slug}
    if bs is None:
        e.update(estado="LS_REMOTE_FALLA", detalle=err); out.append(e); print("🔴", slug, err); continue
    if not bs:
        e.update(estado="SIN_RAMAS"); out.append(e); print("🔴", slug, "sin ramas"); continue
    e["n_ramas"] = len(bs)
    pref = [b for b in ("main", "master") if b in bs] or bs[:1]
    e["ramas_probadas"] = pref
    hallazgos = []
    for rama in pref:
        for g in GRAFIAS:
            cuerpo, code = lector.raw(slug, rama, g)
            if code != "200":
                continue
            a = lector.analiza(cuerpo)
            import hashlib
            a.update(ruta=g, rama=rama,
                     sha12=hashlib.sha256(cuerpo.encode()).hexdigest()[:12])
            hallazgos.append(a)
        if hallazgos:
            break
    e["hallazgos"] = hallazgos
    e["estado"] = "CONCEDE" if any(h["CONCEDE"] for h in hallazgos) else (
        "FICHERO_SIN_VERBO" if hallazgos else "SIN_FICHERO_EN_15_GRAFIAS")
    out.append(e)
    print("%-44s %-26s %s" % (slug, e["estado"],
          " | ".join("%s %s %dB %s" % (h["ruta"], h["familia_NOMBRADA"], h["bytes"], h["sha12"])
                     for h in hallazgos[:3])))

json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "pasada129_candidatos.json"), "w",
                    encoding="utf-8"), indent=1, ensure_ascii=False)
n = sum(1 for e in out if e.get("estado") == "CONCEDE")
print()
print("=== 129-P5: %d de %d candidatos CONCEDEN leyendo el fichero (bar: >= 3) ===" % (n, len(CAND)))
