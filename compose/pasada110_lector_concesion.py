#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion -- pasada 110 (travel). CANAL `raw.githubusercontent.com`.

🔴 `109-D3`: un REPARTO DOBLE es invisible si el lector para en el primer fichero. Se barren TODOS.
🔴 `109-D4` / `108-D4`: el cuerpo de EPL-1.0 y de EUPL **no empieza por su titulo**. Ramas propias.
🔴 `retail 89-D9`: cuatro deletreos no son evidencia de ausencia. Se barren 22 x 2 ramas.
🔴 `108-D6`: `curl https://github.com/<slug>` es 403 UNIVERSAL. Solo `raw`.
🔴 `retail 16a pasada`: `curl -sI` es 403. Se usa `-s -o /dev/null -w '%{http_code}'`.
🔴 `Patron 166`: el campo `license` de la API es UNA ASERCION DE TERCERO, no una concesion.
"""
import os, re, sys, json, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

NOMBRES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "LICENCE.txt",
           "license", "license.md", "license.txt", "COPYING", "COPYING.txt", "COPYRIGHT",
           "LICENSE-MIT", "LICENSE-APACHE", "LICENSE-MIT.txt", "LICENSE-APACHE.txt",
           "MIT-LICENSE", "MIT-LICENSE.txt", "LICENSE.rst", "NOTICE", "UNLICENSE", "LICENSE-BSD"]
RAMAS = ["main", "master"]

# ---- FAMILIAS: el titulo NO siempre encabeza el cuerpo (`109-D4`) ------------------------
def familia_de(t):
    if not t or not t.strip(): return None, "fichero VACIO"
    c = re.sub(r'\s+', ' ', t)[:4000]
    # ramas que NO se reconocen por el titulo
    if re.search(r'THE ACCOMPANYING PROGRAM IS PROVIDED UNDER THE TERMS OF THIS ECLIPSE PUBLIC LICENSE', c, re.I):
        return ("EPL-2.0" if re.search(r'Eclipse Public License\s*-?\s*v?\s*2', c, re.I) else "EPL-1.0"), "cuerpo EPL"
    if re.search(r'European Union Public Licence|EUPL', c, re.I): return "EUPL", "cuerpo/titulo EUPL"
    if re.search(r'Mozilla Public License Version 2\.0', c, re.I): return "MPL-2.0", "titulo"
    if re.search(r'Apache License\s*,?\s*Version 2\.0', c, re.I): return "Apache-2.0", "titulo"
    if re.search(r'GNU AFFERO GENERAL PUBLIC LICENSE', c, re.I):
        return ("AGPL-3.0" if re.search(r'Version 3', c, re.I) else "AGPL"), "titulo"
    if re.search(r'GNU LESSER GENERAL PUBLIC LICENSE', c, re.I):
        return ("LGPL-3.0" if re.search(r'Version 3', c, re.I) else "LGPL-2.1"), "titulo"
    if re.search(r'GNU GENERAL PUBLIC LICENSE', c, re.I):
        return ("GPL-3.0" if re.search(r'Version 3', c, re.I) else "GPL-2.0"), "titulo"
    if re.search(r'Creative Commons', c, re.I):
        m = re.search(r'Attribution[- ](NonCommercial[- ])?(ShareAlike[- ])?', c, re.I)
        return ("CC-BY" + ("-NC" if m and m.group(1) else "") + ("-SA" if m and m.group(2) else "")
                if m else "CC"), "titulo CC"
    if re.search(r'\bPermission is hereby granted, free of charge\b', c, re.I): return "MIT", "cuerpo MIT"
    if re.search(r'Redistribution and use in source and binary forms', c, re.I):
        n = len(re.findall(r'^\s*\d\.', t, re.M))
        return ("BSD-3-Clause" if re.search(r'Neither the name', c, re.I) else "BSD-2-Clause"), f"cuerpo BSD ({n} clausulas)"
    if re.search(r'Permission to use, copy, modify, and(/or)? distribute this software', c, re.I): return "ISC", "cuerpo ISC"
    if re.search(r'This is free and unencumbered software released into the public domain', c, re.I): return "Unlicense", "cuerpo"
    if re.search(r'\bPROPRIETARY\b|All rights reserved\.?\s*$', c, re.I): return "PROPIETARIO?", "🔴 revisar a mano"
    return None, "sin familia reconocida"

def raw(slug, rama, nombre):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"
    p = subprocess.run(["curl", "-s", "-w", "\n%{http_code}", "--max-time", "25", url],
                       capture_output=True, text=True)
    if p.returncode != 0: return None, None
    *cuerpo, cod = p.stdout.split("\n")
    return ("\n".join(cuerpo) if cod.strip() == "200" else None), cod.strip()

SLUGS = json.load(open("compose/pasada110_etiquetas.json", encoding="utf-8"))["110-P2d"]["lista"]
print(f"=== {len(SLUGS)} slugs de dominio NUEVOS. Barrido: {len(NOMBRES)} nombres x {len(RAMAS)} ramas")
# CONTROL POSITIVO y NEGATIVO del canal (`89-D2`)
t, c = raw("torvalds/linux", "master", "COPYING")
print(f"  {'✅' if t else '🔴'} CONTROL POSITIVO torvalds/linux@master:COPYING -> HTTP {c}, {len(t or '')} B")
t2, c2 = raw("torvalds/linux", "master", "NO-EXISTE-110")
print(f"  {'✅' if not t2 else '🔴'} CONTROL NEGATIVO fichero inexistente -> HTTP {c2}")
if not t or t2: sys.exit("🔴 ABORTA: el canal `raw` no pasa sus controles")

out = []
for slug in SLUGS:
    hallados = []
    for rama in RAMAS:
        for nom in NOMBRES:
            cuerpo, cod = raw(slug, rama, nom)
            if cuerpo is None: continue
            fam, como = familia_de(cuerpo)
            hallados.append({"rama": rama, "fichero": nom, "bytes": len(cuerpo.encode()),
                             "familia": fam, "como": como})
    fams = sorted({h["familia"] for h in hallados if h["familia"]})
    doble = len(fams) > 1
    reg = {"slug": slug, "hallados": hallados, "familias": fams,
           "familia_LEIDA": (" Y ".join(fams) if doble else (fams[0] if fams else None)),
           "REPARTO_DOBLE": doble}
    out.append(reg)
    if hallados:
        detalle = ", ".join("{}@{} ({} B)".format(h["fichero"], h["rama"], h["bytes"])
                            for h in hallados)
        print(f"  {'🥇' if doble else '✅'} {slug:<42} {reg['familia_LEIDA']:<22} <- {detalle}")
    else:
        print(f"  🔴 {slug:<42} SIN CONCESION en {len(NOMBRES)}x{len(RAMAS)} = "
              f"{len(NOMBRES)*len(RAMAS)} rutas")
json.dump(out, open("compose/pasada110_concesiones.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n  escrito compose/pasada110_concesiones.json")
print(f"  con concesion LEIDA: {sum(1 for r in out if r['familia_LEIDA'])}/{len(out)}")
