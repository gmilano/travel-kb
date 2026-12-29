#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion -- pasada 102 (travel). Lee la LICENCIA DEL FICHERO.

Heredado literal de la 101 (16 grafias x 2 ramas), con los mismos motivos:
🔴 el campo `license` de la API es una ASEVERACION DE TERCERO (falla 7 de 10 en la 96,
   2 de 11 en `retail` 89, LAS DOS en direccion permisiva).
🔴 `89-D9`: `LICENCE` britanico y `COPYING` existen; 4 grafias los dan por ausentes.
🔴 `curl -sI` es 403 (vigesimocuarta pasada): se usa -o /dev/null -w '%{http_code}'.
🔴 obligacion 82: todo "NO EXISTE" se escribe "NO EXISTE O ES PRIVADO".
🔴 obligacion 117: una huella se publica con la RUTA y la RAMA que la produjeron.
"""
import subprocess, json, hashlib, re, sys

GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
           "COPYING","COPYING.txt","LICENSE-MIT","LICENSE-APACHE","license","license.md",
           "LICENSE.rst","COPYRIGHT","NOTICE","UNLICENSE"]
RAMAS = ["main","master"]
TITULOS = [
 (r'Apache License[,\s]*\n?\s*Version 2\.0', "Apache-2.0"),
 (r'Licensed under the Apache License', "Apache-2.0"),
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
 (r'PolyForm Noncommercial', "PolyForm-Noncommercial-1.0.0"),
 (r'Business Source License', "BSL-1.1"),
 (r'Server Side Public License', "SSPL"),
]
RE_MIT = re.compile(r'MIT License|Permission is hereby granted, free of charge', re.I)
RE_BSD3 = re.compile(r'Redistributions of source code must retain', re.I)

def curl(url):
    r = subprocess.run(["curl","-s","-L","--max-time","25","-w","\n%{http_code}",url],
                       capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    if len(out) != 2: return None, 0
    try: code = int(out[1].strip())
    except Exception: code = 0
    return out[0], code

def vive(slug):
    r = subprocess.run(["git","ls-remote","--exit-code","-h",
                        f"https://github.com/{slug}.git"], capture_output=True, text=True)
    return r.returncode == 0

def clasifica(t):
    for rx, fam in TITULOS:
        if re.search(rx, t, re.I): return fam
    if RE_MIT.search(t): return "MIT"
    if RE_BSD3.search(t):
        return "BSD-3-Clause" if re.search(r'name of the copyright holder', t, re.I) else "BSD-2-Clause"
    return "SIN FAMILIA RECONOCIDA"

def lee(slug, verboso=True):
    if not vive(slug):
        return {"slug": slug, "vive": False, "concesion": "MUERTO O PRIVADO"}
    for rama in RAMAS:
        for g in GRAFIAS:
            url = f"https://raw.githubusercontent.com/{slug}/{rama}/{g}"
            t, code = curl(url)
            if code == 200 and t and t.strip():
                b = t.encode("utf-8")
                h = hashlib.sha256(b).hexdigest()[:12]
                fam = clasifica(t)
                if verboso:
                    print(f"    ✅ {slug}: {fam} · {len(b)} B · `{h}` · {rama}/{g}")
                return {"slug": slug, "vive": True, "concesion": fam, "bytes": len(b),
                        "huella": h, "ruta": f"{rama}/{g}", "sondas": None}
    if verboso:
        print(f"    ⛔ {slug}: SIN CONCESION LEGIBLE EN {len(GRAFIAS)*len(RAMAS)} SONDAS "
              f"({len(GRAFIAS)} grafias x {len(RAMAS)} ramas) -- NO EXISTE O ES PRIVADA")
    return {"slug": slug, "vive": True, "concesion": "SIN CONCESION LEGIBLE",
            "sondas": len(GRAFIAS)*len(RAMAS)}

if __name__ == "__main__":
    slugs = sys.argv[1:]
    out = [lee(s) for s in slugs]
    json.dump(out, open("compose/pasada102_concesiones.json","w"), indent=1, ensure_ascii=False)
    print(f"\n  escrito compose/pasada102_concesiones.json ({len(out)} repos)")
