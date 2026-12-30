#!/usr/bin/env python3
"""138-P1 -- de los 8 repositorios cuya familia publicada descansa SOLO en una mencion de
README, cuantos tienen un FICHERO DE CONCESION de verdad en su rama por defecto REAL.
Predicho y sellado: 2 de 8. ACIERTO en [0,4]; REFUTADA si >= 5.
Canal: raw.githubusercontent.com con `curl -s -o /dev/null -w %{http_code}` (NUNCA -sI: 138-D1).
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 18 grafias. La KB aprendio a su costa que 4 no bastan (89-D9 de retail: LICENCE britanica,
# COPYING); aqui se barren 18 x la rama REAL.
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "LICENCE.txt",
           "COPYING", "COPYING.txt", "COPYING.md", "LICENSE-MIT", "LICENSE-APACHE",
           "license", "license.md", "license.txt", "licence", "LICENSE.rst",
           "COPYRIGHT", "MIT-LICENSE.txt"]

def http(url):
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-m", "25", url],
                       capture_output=True, text=True)
    return r.stdout.strip()

def body(url):
    r = subprocess.run(["curl", "-s", "-m", "25", url], capture_output=True, text=True,
                       errors="replace")
    return r.stdout

def autotest():
    """Controles POSITIVOS y NEGATIVOS; la negativa NO cuenta sola (89-D2 de retail)."""
    ok = []
    # POSITIVO: un fichero que existe de verdad da 200 y trae texto de licencia
    ok.append(("pos_existe", http("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING") == "200"))
    t = body("https://raw.githubusercontent.com/valhalla/valhalla/master/COPYING")
    ok.append(("pos_texto", "MIT" in t or "Permission is hereby granted" in t))
    # NEGATIVO, con la positiva de al lado: un fichero que NO existe da 404
    ok.append(("neg_no_existe", http("https://raw.githubusercontent.com/valhalla/valhalla/master/NO_SUCH_FILE_XYZ") == "404"))
    # POSITIVO de familia: el lector reconoce MIT en su articulado
    # 138-D2: la primera fixture positiva de MIT era un RECORTE de una linea y el lector la
    # rechazo con razon (< 120 bytes, sin MERCHANTABILITY). Se arregla la FIXTURE, no el lector:
    # el articulado integro es lo que un control positivo tiene que llevar.
    MIT_INTEGRA = (
        "MIT License\n\nCopyright (c) 2026 Example\n\n"
        "Permission is hereby granted, free of charge, to any person obtaining a copy of this "
        "software and associated documentation files (the \"Software\"), to deal in the Software "
        "without restriction, including without limitation the rights to use, copy, modify, merge, "
        "publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons "
        "to whom the Software is furnished to do so, subject to the following conditions:\n\n"
        "The above copyright notice and this permission notice shall be included in all copies or "
        "substantial portions of the Software.\n\n"
        "THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, "
        "INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR "
        "PURPOSE AND NONINFRINGEMENT.\n")
    ok.append(("pos_familia_mit", familia(MIT_INTEGRA) == "MIT"))
    # NEGATIVO de familia: un README cualquiera no es una concesion
    ok.append(("neg_familia_readme", familia("# My project\nA travel planner. See LICENSE.") is None))
    bad = [n for n, v in ok if not v]
    if bad:
        sys.exit("CONTROLES FALLIDOS: %s" % bad)
    return ok

def familia(t):
    """Familia leida del ARTICULADO, no de un badge ni de una mencion."""
    if not t or len(t) < 120:
        return None
    u = t.upper()
    if "PERMISSION IS HEREBY GRANTED, FREE OF CHARGE" in u and "MERCHANTABILITY" in u:
        return "MIT"
    if "APACHE LICENSE" in u and "VERSION 2.0" in u and "TERMS AND CONDITIONS" in u:
        return "Apache-2.0"
    if "GNU AFFERO GENERAL PUBLIC LICENSE" in u:
        return "AGPL-3.0"
    if "GNU LESSER GENERAL PUBLIC LICENSE" in u:
        return "LGPL"
    if "GNU GENERAL PUBLIC LICENSE" in u:
        return "GPL"
    if "REDISTRIBUTION AND USE IN SOURCE AND BINARY FORMS" in u:
        return "BSD"
    if "MOZILLA PUBLIC LICENSE" in u:
        return "MPL-2.0"
    if "CC0" in u or "CREATIVE COMMONS" in u:
        return "CC"
    return "OTRA"

ctrl = autotest()

censo = json.load(open(os.path.join(ROOT, "compose", "pasada138_censo.json")))
ramas = json.load(open(os.path.join(ROOT, "compose", "pasada137_ramas.json")))["ramas"]
publicada = censo["p1_familia_publicada"]          # owner_repo -> familia publicada

res = []
for owner_repo in censo["p1_repos"]:
    # el slug real: el prefijo lleva '_' en vez de '/', y ni owner ni repo lo tienen prohibido.
    # Se recupera del mapa de ramas por comparacion normalizada, no partiendo por el primer '_'.
    slug = next((s for s in ramas if s.replace("/", "_") == owner_repo), None)
    rama = ramas.get(slug) if slug else None
    e = {"prefijo": owner_repo, "slug": slug, "rama_real": rama,
         "familia_publicada": publicada.get(owner_repo),
         "grafias_probadas": 0, "encontradas": [], "familia_leida": None, "coincide": None}
    if not slug or not rama:
        e["nota"] = "slug o rama no resueltos: se DECLARA, no se adivina"
        res.append(e); continue
    for g in GRAFIAS:
        url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, g)
        e["grafias_probadas"] += 1
        if http(url) == "200":
            t = body(url)
            f = familia(t)
            e["encontradas"].append({"fichero": g, "bytes": len(t), "familia": f})
            if e["familia_leida"] is None and f not in (None,):
                e["familia_leida"] = f
    if e["encontradas"]:
        pub = (e["familia_publicada"] or "").upper()
        lei = (e["familia_leida"] or "").upper()
        e["coincide"] = bool(lei) and (lei == pub or lei in pub or pub in lei)
    res.append(e)

con_concesion = [e for e in res if e["encontradas"]]
confirman = [e for e in con_concesion if e["coincide"]]
out = {"prediccion": 2, "bar": "[0,4] ACIERTO; >=5 REFUTADA",
       "medido_con_concesion": len(con_concesion),
       "confirman_familia": len(confirman),
       "grafias_por_repo": len(GRAFIAS),
       "controles": [[n, v] for n, v in ctrl],
       "filas": res}
json.dump(out, open(os.path.join(ROOT, "compose", "pasada138_mencion.json"), "w"),
          ensure_ascii=False, indent=1)
print("controles:", [n for n, v in ctrl], "TODOS PASAN")
print("grafias por repo:", len(GRAFIAS))
for e in res:
    print("%-48s rama=%-18s pub=%-10s leida=%-10s coincide=%s  %s" % (
        e["slug"] or e["prefijo"], e["rama_real"], e["familia_publicada"],
        e["familia_leida"], e["coincide"],
        ",".join(x["fichero"] for x in e["encontradas"]) or "-- NINGUNA DE LAS 18 --"))
print()
print("MEDIDO con fichero de concesion:", len(con_concesion), "de 8   (predicho 2, bar [0,4])")
print("de esos, confirman la familia publicada:", len(confirman))
