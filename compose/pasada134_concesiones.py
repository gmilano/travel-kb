#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 134 -- `134-P6` y `134-P7`. CON RED.

Verifica candidatos de viaje: EXISTENCIA por `git ls-remote`, metadatos por
`gh api search/repositories` y **LICENCIA LEIDA DEL FICHERO** con `lector_concesion_v6.py`
sobre una rejilla de 15 grafias x 2 ramas. **Nunca del campo `license` de la API**, que esta
KB lleva midiendo como ASERCION DE TERCERO (y `retail` la midio mal en 2 de 11 filas, las dos
en direccion permisiva).
"""
import json, os, subprocess, sys, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("V6", os.path.join(AQUI, "lector_concesion_v6.py"))
V6 = importlib.util.module_from_spec(spec); spec.loader.exec_module(V6)
if not V6.autotest():
    sys.exit("controles no pasan")

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.TXT", "LICENCE", "LICENCE.md",
           "LICENCE.txt", "COPYING", "COPYING.txt", "COPYING.LESSER", "LICENSE-MIT",
           "LICENSE-APACHE", "license", "license.md", "README.md"]
RAMAS = ["main", "master"]
CANDIDATOS = [c.strip() for c in sys.argv[1:] if c.strip()]


def existe(slug):
    r = subprocess.run(["git", "ls-remote", "--symref", "https://github.com/%s" % slug, "HEAD"],
                       capture_output=True, text=True, timeout=60)
    return r.returncode == 0 and bool(r.stdout.strip()), r.stdout.strip()[:120]


def meta(slug):
    r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                        "-f", "q=repo:%s" % slug,
                        "--jq", ".items[0] | {stars:.stargazers_count, pushed:.pushed_at, "
                                "lic:.license.spdx_id, desc:.description, lang:.language}"],
                       capture_output=True, text=True, timeout=90)
    try:
        return json.loads(r.stdout.strip()) if r.stdout.strip() not in ("", "null") else {}
    except Exception:
        return {"error": (r.stdout or r.stderr)[:120]}


out = {}
for slug in CANDIDATOS:
    vive, ref = existe(slug)
    if not vive:
        out[slug] = {"existe": False}
        print("❌ %-46s NO EXISTE (ls-remote falla)" % slug)
        continue
    m = meta(slug)
    hallado, sondas = None, 0
    for rama in RAMAS:
        for g in GRAFIAS:
            sondas += 1
            cuerpo, code = V6.raw(slug, rama, g)
            if cuerpo is None:
                continue
            a = V6.analiza(cuerpo)
            if a["CONCEDE"]:
                hallado = dict(a, fichero=g, rama=rama); break
            if hallado is None and a["familia_NOMBRADA"]:
                hallado = dict(a, fichero=g, rama=rama)   # nombra pero no concede: se guarda
        if hallado and hallado.get("CONCEDE"):
            break
    out[slug] = {"existe": True, "api": m, "sondas": sondas,
                 "leido": hallado, "ref": ref}
    print("✅ %-46s ★%-7s push=%-11s API_lic=%-14s | FICHERO: %s@%s -> %s / CONCEDE=%s" % (
        slug, m.get("stars", "?"), str(m.get("pushed", "?"))[:10], m.get("lic", "?"),
        (hallado or {}).get("fichero", "—"), (hallado or {}).get("rama", "—"),
        (hallado or {}).get("familia_NOMBRADA", "—"), (hallado or {}).get("CONCEDE", "—")))

json.dump(out, open(os.path.join(AQUI, "pasada134_concesiones.json"), "w"),
          ensure_ascii=False, indent=1)
print("\nverificados: %d" % len(out))
