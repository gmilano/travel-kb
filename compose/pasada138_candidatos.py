#!/usr/bin/env python3
"""138-M2 -- la cosecha de las 8 consultas mandadas (4 globales + 4 regionales).
Ningun repositorio se publica sin: existencia por --symref, rama por defecto REAL, estrellas y
pushed_at por search/repositories, y LICENCIA LEIDA DEL FICHERO (nunca el badge ni la API).
"""
import json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

CAND = ["zero-to-mastery/travel-guide", "alibaba-flyai/flyai-skill",
        "JourniOne-ai/JourniOne-Planning-Skills", "pydevcasts/travelai",
        "Trunks820/Yuntu", "michaelpersonal/trip-optimizer",
        "browser-use/browser-use", "All-Hands-AI/OpenHands"]
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING", "LICENSE-MIT",
           "license", "license.md", "LICENSES/MIT.txt", "LICENSE.rst"]

def sh(a):
    return subprocess.run(a, capture_output=True, text=True, errors="replace").stdout
def code(u):
    return subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","-m","30",u],
                          capture_output=True, text=True).stdout.strip()
def familia(t):
    if not t or len(t) < 120: return None
    u = t.upper()
    if "PERMISSION IS HEREBY GRANTED, FREE OF CHARGE" in u and "MERCHANTABILITY" in u: return "MIT"
    if "APACHE LICENSE" in u and "VERSION 2.0" in u: return "Apache-2.0"
    if "GNU AFFERO GENERAL PUBLIC LICENSE" in u: return "AGPL-3.0"
    if "GNU LESSER GENERAL PUBLIC LICENSE" in u: return "LGPL"
    if "GNU GENERAL PUBLIC LICENSE" in u: return "GPL"
    if "REDISTRIBUTION AND USE IN SOURCE AND BINARY FORMS" in u: return "BSD"
    if "MOZILLA PUBLIC LICENSE" in u: return "MPL-2.0"
    return "OTRA"

# control POSITIVO y NEGATIVO antes de leer nada
assert code("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING") == "200"
assert code("https://raw.githubusercontent.com/valhalla/valhalla/master/NOPE_XYZ") == "404"
print("controles: pos_200 + neg_404 OK (y NUNCA -sI, por 138-D1)\n")

res = []
for slug in CAND:
    sym = sh(["git", "ls-remote", "--symref", "https://github.com/%s" % slug, "HEAD"])
    rama = None
    for ln in sym.splitlines():
        if ln.startswith("ref: refs/heads/"):
            rama = ln.split("refs/heads/")[1].split()[0]
    existe = bool(rama)
    api = sh(["gh", "api", "-X", "GET", "search/repositories", "-f", "q=repo:%s" % slug,
              "--jq", ".items[0] | {default_branch, stargazers_count, pushed_at, lic: .license.spdx_id}"])
    try:
        meta = json.loads(api) if api.strip() and api.strip() != "null" else {}
    except Exception:
        meta = {}
    hall = []
    if existe:
        for g in GRAFIAS:
            u = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, g)
            if code(u) == "200":
                t = sh(["curl", "-s", "-m", "30", u])
                hall.append({"fichero": g, "bytes": len(t), "familia": familia(t)})
    e = {"slug": slug, "existe": existe, "rama_real": rama,
         "stars": meta.get("stargazers_count"), "pushed_at": meta.get("pushed_at"),
         "licencia_API_tercero": meta.get("lic"),
         "licencia_LEIDA": next((h["familia"] for h in hall if h["familia"]), None),
         "fichero_leido": next((h["fichero"] for h in hall if h["familia"]), None),
         "grafias_probadas": len(GRAFIAS)}
    res.append(e)
    print("%-42s existe=%-5s rama=%-8s %7s*  API=%-14s LEIDA=%-10s [%s]" % (
        slug, existe, rama or "-", e["stars"] if e["stars"] is not None else "?",
        e["licencia_API_tercero"], e["licencia_LEIDA"] or "NINGUNA", e["fichero_leido"] or "-"))

json.dump({"consultas_mandadas": 8, "candidatos": len(CAND), "filas": res},
          open(os.path.join(AQUI, "pasada138_candidatos.json"), "w"), ensure_ascii=False, indent=1)
pub = [e for e in res if e["existe"] and e["licencia_LEIDA"]]
print()
print("publicables (existen Y con concesion LEIDA):", len(pub), "de", len(CAND))
