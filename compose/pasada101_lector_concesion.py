#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion -- pasada 101 (travel). Lee la LICENCIA DEL FICHERO.

🔴 POR QUE NO SE USA EL CAMPO `license` DE LA API: medido en esta KB (pasada 96:
   falla en 7 de 10) y en `retail` (`89`: mal en 2 de 11, LAS DOS en direccion
   permisiva). Es una ASEVERACION DE TERCERO, no una concesion.
🔴 `89-D9` de retail, comprado y aplicado: `LICENCE` britanico y `COPYING` existen
   y una sonda de 4 grafias los da por ausentes. Se barren 16 grafias x 2 ramas.
🔴 `curl -sI` es 403 (vigesimotercera pasada): se usa -o /dev/null -w '%{http_code}'.
🔴 obligacion 82: todo "NO EXISTE" se escribe "NO EXISTE O ES PRIVADO".
🔴 obligacion 117: una huella se publica con la RUTA y la RAMA que la produjeron.
"""
import subprocess, json, hashlib, re, sys

SLUGS = json.load(open("compose/pasada101_canal_api.json", encoding="utf-8"))
GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
           "COPYING","COPYING.txt","LICENSE-MIT","LICENSE-APACHE","license","license.md",
           "LICENSE.rst","COPYRIGHT","NOTICE","UNLICENSE"]
RAMAS = ["main","master"]

TITULOS = [
 (r'Apache License\s*\n?\s*Version 2\.0', "Apache-2.0"),
 (r'GNU AFFERO GENERAL PUBLIC LICENSE\s*\n?\s*Version 3', "AGPL-3.0"),
 (r'GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 3', "GPL-3.0"),
 (r'GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 2', "GPL-2.0"),
 (r'GNU LESSER GENERAL PUBLIC LICENSE\s*\n?\s*Version 3', "LGPL-3.0"),
 (r'Mozilla Public License Version 2\.0', "MPL-2.0"),
 (r'European Union Public Licence\s*v?\s*1\.2|EUPL.{0,10}1\.2', "EUPL-1.2"),
 (r'Attribution 4\.0 International', "CC-BY-4.0"),
 (r'CC0 1\.0 Universal', "CC0-1.0"),
 (r'The Unlicense|This is free and unencumbered software', "Unlicense"),
 (r'\bISC License\b', "ISC"),
 (r'BOOST SOFTWARE LICENSE', "BSL-1.0"),
]

def curl(url):
    r = subprocess.run(["curl","-s","-L","--max-time","25","-w","\n%{http_code}",url],
                       capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    if len(out) != 2: return None, 0
    try: code = int(out[1].strip())
    except Exception: code = 0
    return out[0], code

def clasifica(t):
    for rx, fam in TITULOS:
        if re.search(rx, t, re.I): return fam, "titulo-canonico"
    # MIT se reconoce por su concesion, no por un titulo
    if re.search(r'Permission is hereby granted, free of charge', t, re.I):
        if re.search(r'without restriction, including without limitation the rights', t, re.I):
            return "MIT", "concesion-MIT"
        return "MIT-variante", "concesion-MIT-parcial"
    if re.search(r'Redistribution and use in source and binary forms', t, re.I):
        cond = len(re.findall(r'^\s*\d\.', t, re.M))
        noend = bool(re.search(r'without specific prior written permission', t, re.I))
        if cond >= 3 or noend: return "BSD-3-Clause", "estructura-clausulas"
        return "BSD-2-Clause", "estructura-clausulas"
    return "SIN FAMILIA RECONOCIDA", "cuerpo-no-clasificado"

res = {}
for slug in SLUGS:
    # existencia por ls-remote (no por curl -sI, que es 403)
    lr = subprocess.run(["git","ls-remote","--heads",f"https://github.com/{slug}"],
                        capture_output=True, text=True, timeout=60)
    vivo = lr.returncode == 0 and bool(lr.stdout.strip())
    ramas_vivas = re.findall(r'refs/heads/(\S+)', lr.stdout) if vivo else []
    r = {"vivo": vivo, "ramas": ramas_vivas[:6], "sondas": 0}
    hallado = None
    for rama in RAMAS:
        if ramas_vivas and rama not in ramas_vivas: continue
        for g in GRAFIAS:
            r["sondas"] += 1
            body, code = curl(f"https://raw.githubusercontent.com/{slug}/{rama}/{g}")
            if code == 200 and body and len(body) > 40:
                fam, canal = clasifica(body)
                hallado = {"ruta": f"{rama}/{g}", "bytes": len(body.encode()),
                           "sha12": hashlib.sha256(body.encode()).hexdigest()[:12],
                           "familia": fam, "canal": canal,
                           "linea1": body.strip().split("\n")[0][:80]}
                break
        if hallado: break
    r["concesion"] = hallado or {"familia": "SIN CONCESION LEGIBLE",
                                 "nota": f"NO EXISTE O ES PRIVADA en {r['sondas']} sondas"}
    r["api_dice"] = SLUGS[slug]["api_license"]
    res[slug] = r
    c = r["concesion"]
    print(f"{slug:<48} vivo={vivo} sondas={r['sondas']:>2} "
          f"API={str(r['api_dice']):<13} FICHERO={c['familia']}"
          + (f" ({c['ruta']}, {c['bytes']} B, {c['sha12']})" if "ruta" in c else ""))
    if "linea1" in c: print(f"{'':>50}linea 1: {c['linea1']!r}")

json.dump(res, open("compose/pasada101_concesiones.json","w"), indent=1, ensure_ascii=False)
print("\nescrito compose/pasada101_concesiones.json")
# --- desacuerdos API vs FICHERO (obligacion 118: con su suma) ------------
ac = de = sinapi = 0
for s, r in res.items():
    a, f = r["api_dice"], r["concesion"]["familia"]
    if a is None or a == "NOASSERTION": sinapi += 1
    elif a == f: ac += 1
    else: de += 1; print(f"  🔴 DESACUERDO {s}: API dice {a}, el FICHERO dice {f}")
print(f"\n  API coincide {ac} · DESACUERDA {de} · API no dice nada {sinapi} · suma {ac+de+sinapi} de {len(res)}")
