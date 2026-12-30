#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 132 — lee la CONCESION del FICHERO para los candidatos nuevos.

🔴 No usa el campo `license` de la API (asercion de tercero, `131`).
🔴 No usa `curl github.com/<slug>` como prueba de existencia (`131-D2`: 403 universal).
🔴 Barre MUCHAS grafias y DOS ramas (`89-D9` de retail: LICENCE britanico, COPYING).
"""
import json, os, subprocess, sys
import importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(AQUI, "lector_concesion_v4.py"))
lector = importlib.util.module_from_spec(spec); spec.loader.exec_module(lector)

DESTINO = os.path.join(AQUI, "pasada132_cuerpos")

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
           "LICENCE.txt", "COPYING", "COPYING.txt", "LICENSE-MIT", "license",
           "license.md", "License", "License.md", "NOTICE", "README.md"]
RAMAS = ["main", "master"]

SLUGS = [s.strip() for s in sys.argv[1:] if s.strip()]

def raw(slug, rama, ruta):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{ruta}"
    p = subprocess.run(["curl", "-s", "-o", "-", "-w", "\n@@%{http_code}",
                        "--max-time", "25", url], capture_output=True, text=True)
    sal = p.stdout
    if "\n@@" not in sal:
        return None, "sin_codigo"
    cuerpo, _, cod = sal.rpartition("\n@@")
    return (cuerpo if cod.strip() == "200" else None), cod.strip()

out = {}
for slug in SLUGS:
    reg = {"grafias_probadas": 0, "encontrados": [], "veredicto": None}
    for rama in RAMAS:
        for g in GRAFIAS:
            reg["grafias_probadas"] += 1
            cuerpo, cod = raw(slug, rama, g)
            if cuerpo is None:
                continue
            fam, via = lector.familia(cuerpo)
            ok, v, q, neg = lector.concede(cuerpo)
            reg["encontrados"].append({
                "rama": rama, "fichero": g, "bytes": len(cuerpo.encode()),
                "familia": fam, "via": via, "CONCEDE": ok,
                "verbos": v, "punteros": q, "niega": neg,
            })
            nom = f"{slug.replace('/','_')}__{rama}__{g.replace('/','_')}"
            with open(os.path.join(DESTINO, nom), "w", encoding="utf-8") as fh:
                fh.write(cuerpo)
        if any(e["rama"] == rama and e["fichero"] != "README.md"
               for e in reg["encontrados"]):
            break   # ya hay concesion propia en esta rama
    conc = [e for e in reg["encontrados"] if e["CONCEDE"]]
    reg["veredicto"] = ("CONCEDE:" + ",".join(sorted({str(e["familia"]) for e in conc}))
                        ) if conc else "SIN_CONCESION_LOCALIZABLE"
    out[slug] = reg
    print(f"{slug:45s} {reg['veredicto']}", flush=True)

with open(os.path.join(AQUI, "pasada132_concesiones.json"), "w",
          encoding="utf-8") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)
