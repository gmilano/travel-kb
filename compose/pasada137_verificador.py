#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- verificador de candidatos y RE-verificador de filas publicadas.

Sirve a `137-P5` (saturacion del canal de descubrimiento) y `137-P6` (el canal de
verificacion paga mas que el de descubrimiento).

Metodo, en este orden y sin saltarse ninguno:
 1. existencia + RAMA POR DEFECTO con **una** sonda `ls-remote --symref` (`136-P4`).
    🔴 La rama por defecto se RESUELVE, no se asume: `137-P4` midio que **25 de 221**
    repos de este corpus tienen por defecto una rama que no es `main` ni `master`.
 2. el fichero de concesion se busca en **15 grafias** sobre la rama por defecto
    (`89-D9` de `retail`: una sonda de 4 grafias casi publica dos Apache-2.0 como sin
    licencia; `LICENCE` britanica y `COPYING` existen de verdad en este corpus).
 3. la familia sale de **LEER EL CUERPO** con `V8.analiza`, nunca del campo `license`
    de la API (`136`: `NOASSERTION` en 11 de 11 licencias no estandar) ni de un badge.
 4. estrellas y `pushed_at` por `gh api search/repositories`, declarados como DATO DE
    TERCERO y nunca como licencia.

`curl -sI` es 403 en esta flota: se mide con `curl -s -o /dev/null -w '%{http_code}'`.
"""
import os, re, sys, json, subprocess
import concurrent.futures as cf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lector_concesion_v8 as V8

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.TXT", "license", "license.md",
           "license.txt", "LICENCE", "LICENCE.md", "LICENSE-MIT", "LICENSE-APACHE",
           "COPYING", "COPYING.txt", "COPYRIGHT", "NOTICE"]

def sh(cmd, timeout=40):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return 124, "", "TIMEOUT"

def symref(slug):
    c, o, e = sh(["git", "ls-remote", "--symref",
                  "https://github.com/%s.git" % slug, "HEAD"])
    if c != 0:
        return None, "ERROR: " + e.strip().replace("\n", " ")[:140]
    m = re.search(r'^ref:\s+refs/heads/(\S+)\s+HEAD', o, re.M)
    return (m.group(1), "OK") if m else (None, "SIN_SYMREF")

def raw(slug, rama, fich):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, fich)
    c, o, e = sh(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", url])
    if o.strip() != "200":
        return None, o.strip()
    c, o, e = sh(["curl", "-s", url])
    return o, "200"

def api(slug):
    c, o, e = sh(["gh", "api", "-X", "GET", "search/repositories",
                  "-f", "q=repo:%s" % slug,
                  "--jq", ".items[0] | {stars: .stargazers_count, pushed_at: .pushed_at, "
                          "license: (.license.spdx_id // \"(ninguna)\"), archived: .archived, "
                          "full_name: .full_name, desc: .description}"])
    if c != 0 or not o.strip():
        return {"error": (e or "sin resultado").strip()[:120]}
    try:
        return json.loads(o)
    except Exception:
        return {"error": "json ilegible: " + o[:120]}

def verifica(slug):
    out = {"slug": slug}
    rama, est = symref(slug)
    out["rama_por_defecto"], out["existencia"] = rama, est
    if not rama:
        return out
    out["api_TERCERO"] = api(slug)
    hallados = {}
    for g in GRAFIAS:
        txt, code = raw(slug, rama, g)
        if txt is not None:
            hallados[g] = {"bytes": len(txt.encode()), **V8.analiza(txt)}
    out["grafias_probadas"] = len(GRAFIAS)
    out["concesiones_LEIDAS"] = hallados
    out["n_concesiones"] = len(hallados)
    return out

def main():
    slugs = [s.strip() for s in sys.argv[1:] if s.strip()]
    res = []
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        for r in ex.map(verifica, slugs):
            res.append(r)
    salida = os.path.join(AQUI, "pasada137_verificacion.json")
    previo = []
    if os.path.exists(salida):
        try: previo = json.load(open(salida))
        except Exception: previo = []
    porslug = {x["slug"]: x for x in previo}
    for r in res: porslug[r["slug"]] = r
    with open(salida, "w") as fh:
        json.dump(sorted(porslug.values(), key=lambda x: x["slug"]), fh, indent=1, ensure_ascii=False)
    for r in res:
        print("=" * 78)
        print("%s   rama=%s   %s" % (r["slug"], r.get("rama_por_defecto"), r["existencia"]))
        if r.get("api_TERCERO"):
            print("   API (dato de tercero):", json.dumps(r["api_TERCERO"], ensure_ascii=False)[:300])
        for g, d in r.get("concesiones_LEIDAS", {}).items():
            print("   · %-14s %6dB  familia=%-26s via=%-12s CONCEDE=%s SPDX=%s"
                  % (g, d["bytes"], d["familia_NOMBRADA"], d["via_familia"], d["CONCEDE"], d["SPDX"]))
            print("       titulo: %s" % d["titulo"][:110])
        if r.get("rama_por_defecto") and not r.get("concesiones_LEIDAS"):
            print("   🔴 NINGUNA de las 15 grafias devuelve 200 en la rama por defecto")

main()
