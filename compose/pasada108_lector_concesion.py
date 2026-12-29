#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LECTOR DE CONCESION v4 -- pasada 108 (travel).
Corrige los defectos medidos por esta KB y los nombra:
 `107-D5` LA VERSION SE ATA: un texto que NOMBRA otra familia derrota al nombre solo.
          (MPL-2.0 cita la GNU GPL; el §13 de la GPL-3.0 se titula «Use with the GNU AGPL».)
 `107-D6` `%{http_code}` OBLIGATORIO: «404: Not Found» son 14 bytes y se leian como concesion.
 `89-D9`  MUCHAS GRAFIAS: `LICENCE` (britanica), `COPYING`, `LICENSE.md`, `LICENSE.txt`...
 `retail` `curl -sI` es 403 en este entorno: se usa `-o /dev/null -w '%{http_code}'`.
 `Patron 153` la familia se resuelve por ORDEN y se COMPRUEBA por TAMAÑO.
"""
import subprocess, re, json, sys, os, hashlib
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GRAFIAS = ["LICENSE","LICENCE","LICENSE.md","LICENCE.md","LICENSE.txt","LICENCE.txt",
           "COPYING","COPYING.txt","LICENSE-MIT","LICENSE-APACHE","license","licence",
           "LICENSE.rst","MIT-LICENSE","UNLICENSE"]
RAMAS = ["main","master"]
# huellas canonicas medidas por esta KB (`107-M2`)
HUELLA = {"MIT": (1000, 1200), "Apache-2.0": (11200, 11400), "GPL-3.0": (34900, 35400),
          "AGPL-3.0": (34300, 34700), "GPL-2.0": (17600, 18200), "MPL-2.0": (16600, 16800),
          "BSD-3-Clause": (1300, 1600), "LGPL-3.0": (7000, 7700), "ISC": (700, 850)}

def fetch(slug, rama, g):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{g}"
    p = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}",url],
                       capture_output=True, text=True, timeout=60)
    if p.stdout.strip() != "200": return None, p.stdout.strip()
    q = subprocess.run(["curl","-s",url], capture_output=True, text=True, timeout=60)
    return q.stdout, "200"

def familia(t):
    """ORDEN importa y la VERSION se ata (`107-D5`). Devuelve (familia, por_que)."""
    cab = t[:400]
    if re.search(r'Mozilla Public License', t[:2000], re.I): return "MPL-2.0", "cabecera MPL"
    if re.search(r'GNU AFFERO GENERAL PUBLIC LICENSE', cab, re.I): return "AGPL-3.0", "cabecera AGPL"
    if re.search(r'GNU LESSER GENERAL PUBLIC LICENSE', cab, re.I): return "LGPL-3.0", "cabecera LGPL"
    if re.search(r'GNU GENERAL PUBLIC LICENSE', cab, re.I):
        v = re.search(r'Version\s+([23])', cab, re.I)
        return (f"GPL-{v.group(1)}.0" if v else "GPL-?"), f"cabecera GPL, version ATADA={v.group(1) if v else '?'}"
    if re.search(r'Apache License', cab, re.I): return "Apache-2.0", "cabecera Apache"
    if re.search(r'Permission is hereby granted, free of charge', t, re.I): return "MIT", "cuerpo MIT"
    if re.search(r'Redistribution and use in source and binary', t, re.I):
        n = len(re.findall(r'^\s*\d\.', t, re.M))
        return ("BSD-3-Clause" if "endorse" in t.lower() else "BSD-2-Clause"), f"cuerpo BSD ({n} clausulas)"
    if re.search(r'Permission to use, copy, modify, and/or distribute', t, re.I): return "ISC", "cuerpo ISC"
    if re.search(r'Creative Commons', t[:1500], re.I):
        for k in ["CC0","BY-NC-SA","BY-SA","BY-NC","BY"]:
            if re.search(k.replace("-", r'[\s\-]'), t[:1500], re.I): return f"CC-{k}", "Creative Commons"
        return "CC-?", "Creative Commons sin variante"
    if re.search(r'Open Data Commons|ODbL', t[:1500], re.I): return "ODbL", "ODC"
    if re.search(r'\bThe Unlicense\b|unlicense\.org', t, re.I): return "Unlicense", "Unlicense"
    return "DESCONOCIDA", "ningun patron"

SLUGS = sys.argv[1:]
out = {}
for slug in SLUGS:
    rec = {"slug": slug, "hallazgos": [], "codigos": {}}
    for rama in RAMAS:
        for g in GRAFIAS:
            t, code = fetch(slug, rama, g)
            rec["codigos"][f"{rama}/{g}"] = code
            if t is None: continue
            b = t.encode("utf-8")
            fam, por = familia(t)
            sha = hashlib.sha256(b).hexdigest()[:12]
            rango = HUELLA.get(fam)
            coh = "n/a" if not rango else ("✅ coherente" if rango[0] <= len(b) <= rango[1]
                                            else f"🔴 FUERA del cumulo {rango}")
            rec["hallazgos"].append({"ruta": f"{rama}/{g}", "bytes": len(b), "sha256_12": sha,
                                     "familia": fam, "por_que": por, "huella": coh})
        if rec["hallazgos"]: break
    out[slug] = rec
    print(f"\n=== {slug}")
    if not rec["hallazgos"]:
        print(f"    🔴 NINGUN FICHERO DE CONCESION en {len(GRAFIAS)} grafias x {len(RAMAS)} ramas")
        print(f"       codigos distintos: {sorted(set(rec['codigos'].values()))}")
    for h in rec["hallazgos"]:
        print(f"    ✅ {h['ruta']}: {h['bytes']} B · sha {h['sha256_12']} · {h['familia']}"
              f"  ({h['por_que']}) · huella {h['huella']}")
json.dump(out, open("compose/pasada108_concesiones.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada108_concesiones.json")
