#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 128 -- `128-P7`: candidatos nuevos, verificados LEYENDO el fichero.

No se escribe fila sin: (1) existencia por `git ls-remote`, (2) concesion LEIDA
con `lector_concesion_v4.py`, (3) estrellas y `pushed_at` por `search/repositories`.
🔴 El campo `license` de la API NO es instrumento: se imprime al lado para
comparar, nunca para decidir.
"""
import os, sys, json, subprocess, re
R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
import lector_concesion_v4 as V4
import pasada128_estilos as E

CAND = ["yealexchen/flyai", "virajmishra1/wander-agent", "michaelpersonal/trip-optimizer",
        "Trunks820/Yuntu", "pydevcasts/travelai", "embabel/embabel-agent"]
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "LICENCE"]
RAMAS = ["main", "master"]

def lsremote(slug):
    r = subprocess.run(["git", "ls-remote", "--heads",
                        "https://github.com/%s" % slug],
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        return None, r.stderr.strip()[:80]
    return [l.split("refs/heads/")[-1] for l in r.stdout.strip().splitlines() if l], ""

def api(slug):
    r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                        "-f", "q=repo:%s" % slug], capture_output=True, text=True, timeout=60)
    try:
        d = json.loads(r.stdout)
        if d.get("items"):
            it = d["items"][0]
            return {"stars": it.get("stargazers_count"), "pushed_at": it.get("pushed_at"),
                    "api_license": (it.get("license") or {}).get("spdx_id"),
                    "desc": (it.get("description") or "")[:90]}
    except Exception:
        pass
    return {}

res = []
for s in CAND:
    ramas, err = lsremote(s)
    if ramas is None:
        print("%-34s 🔴 ls-remote fallo: %s" % (s, err)); res.append({"slug": s, "estado":"NO_EXISTE"}); continue
    meta = api(s)
    hall = None
    for rama in (RAMAS + ramas):
        for g in GRAFIAS:
            t, via = E.cuerpo(s, rama, g)
            if t is not None and len(t.strip()) > 40:
                hall = (rama, g, t); break
        if hall: break
    if not hall:
        print("%-34s ramas=%-22s 🔴 SIN CONCESION en %d grafias" % (s, ",".join(ramas)[:22], len(GRAFIAS)))
        res.append({"slug": s, "estado": "SIN_CONCESION", "ramas": ramas, **meta}); continue
    rama, g, txt = hall
    fam, via = V4.familia(txt)
    ok, v, q, n = V4.concede(txt)
    res.append({"slug": s, "rama": rama, "ruta": g, "bytes": len(txt.encode()),
                "familia_LEIDA": fam, "CONCEDE": ok, "verbos": v, "via": via, **meta})
    print("%-34s %-6s %-12s %-7d %-5s %-5s api=%-12s %s" % (
        s[:34], rama, str(fam)[:12], len(txt.encode()),
        "si" if ok else "NO", "★%s" % meta.get("stars","?"),
        str(meta.get("api_license"))[:12], str(meta.get("pushed_at"))[:10]))

print()
print("=== `128-P7` ===")
usables = [r for r in res if r.get("CONCEDE") and r.get("familia_LEIDA") in
           ("MIT","Apache-2.0","BSD-3","BSD-2","ISC")]
print("candidatos: %d · con concesion LEIDA y permisiva: %d" % (len(CAND), len(usables)))
for u in usables:
    print("   ✅ %-34s %-11s ★%-6s %s" % (u["slug"], u["familia_LEIDA"], u.get("stars"), u.get("desc","")[:60]))
print()
print("🔴 discrepancias fichero-vs-API:")
for r in res:
    if r.get("familia_LEIDA") and r.get("api_license") and \
       r["api_license"] not in (r["familia_LEIDA"], r["familia_LEIDA"]+"-1.0"):
        print("   · %-34s LEIDA=%-11s API=%s" % (r["slug"], r["familia_LEIDA"], r["api_license"]))

json.dump(res, open(os.path.join(R, "pasada128_candidatos.json"), "w"), indent=1, ensure_ascii=False)
