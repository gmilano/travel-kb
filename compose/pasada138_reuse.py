#!/usr/bin/env python3
"""138-D3 -- un barrido de 18 grafias EN LA RAIZ no ve el layout REUSE, que pone las concesiones
en LICENSES/. Se prueba sobre los 7 repos que quedaron sin concesion en 138-P1. CERO suposiciones:
si aparece, el numero de 138-P1 sube y se publica subido."""
import json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P1 = json.load(open(os.path.join(ROOT, "compose", "pasada138_mencion.json")))

RUTAS = ["LICENSES/AGPL-3.0-or-later.txt", "LICENSES/CC0-1.0.txt", "LICENSES/MIT.txt",
         "LICENSES/Apache-2.0.txt", "LICENSES/LGPL-3.0-or-later.txt", "LICENSES/GPL-3.0-or-later.txt",
         "LICENSE/LICENSE", "docs/LICENSE", ".reuse/dep5", "REUSE.toml",
         "LICENSES/LGPL-2.1-or-later.txt", "LICENSES/BSD-3-Clause.txt"]

def http(u):
    return subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","-m","25",u],
                          capture_output=True, text=True).stdout.strip()

# control POSITIVO sobre un repo REUSE conocido FUERA de la poblacion, y NEGATIVO al lado
ctrl_pos = http("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING") == "200"
ctrl_neg = http("https://raw.githubusercontent.com/valhalla/valhalla/master/LICENSES/MIT.txt") == "404"
assert ctrl_pos and ctrl_neg, ("controles", ctrl_pos, ctrl_neg)

res = []
for e in P1["filas"]:
    if e["encontradas"]:
        continue
    slug, rama = e["slug"], e["rama_real"]
    hall = []
    for r in RUTAS:
        if http("https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, r)) == "200":
            hall.append(r)
    res.append({"slug": slug, "rama": rama, "familia_publicada": e["familia_publicada"],
                "rutas_probadas": len(RUTAS), "encontradas": hall})
    print("%-42s %-12s %s" % (slug, rama, hall or "-- nada en 12 rutas REUSE --"))

json.dump({"controles": {"pos": ctrl_pos, "neg": ctrl_neg}, "rutas": RUTAS, "filas": res},
          open(os.path.join(ROOT, "compose", "pasada138_reuse.json"), "w"),
          ensure_ascii=False, indent=1)
con = [r for r in res if r["encontradas"]]
print()
print("repos con concesion en layout REUSE/subdirectorio:", len(con), "de", len(res))
print("=> 138-P1 corregido:", P1["medido_con_concesion"] + len(con), "de 8")
