#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesiones -- pasada 103 (travel). LA LICENCIA SE LEE DEL FICHERO.

🔴 `89-D9` de retail: una sonda de 4 grafias casi publica dos Apache-2.0 como
   "sin licencia" (`LICENCE` britanica, `COPYING`). Aqui se barren 18 grafias x 2 ramas.
🔴 El campo `license` de la API es UNA AFIRMACION DE TERCERO (retail lo midio mal en
   2 de 11 filas, las dos en direccion PERMISIVA). Se publica lado a lado con lo leido.
🔴 `102-D5`: la forma NOTICIA CORTA ("Licensed under the Apache License, Version 2.0")
   rompia un regex que exigia salto de linea. La coma SALE de la clase.
📌 Nuevo de esta pasada: familias en CHINO/JAPONES/COREANO, porque el barrido CJK
   puede traer concesiones redactadas en esos idiomas (el analogo exacto de la
   nominacion 2 de retail sobre castellano y portugues).
"""
import subprocess, json, re, sys, hashlib

GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
           "COPYING","COPYING.txt","LICENSE-MIT","LICENSE-APACHE","license","license.md",
           "license.txt","LICENSE.rst","NOTICE","COPYRIGHT","LICENSE-2.0.txt","MIT-LICENSE"]
RAMAS = ["main","master"]

FAMILIAS = [
 ("Apache-2.0", r'Apache License\s*,?\s*Version\s*2\.0|apache\.org/licenses/LICENSE-2\.0'),
 ("MIT",        r'\bMIT License\b|Permission is hereby granted, free of charge'),
 ("BSD-3-Clause", r'Redistributions of source code must retain.*?Neither the name'),
 ("BSD-2-Clause", r'Redistribution and use in source and binary forms'),
 ("GPL-3.0",    r'GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 3'),
 ("GPL-2.0",    r'GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 2'),
 ("AGPL-3.0",   r'GNU AFFERO GENERAL PUBLIC LICENSE'),
 ("LGPL",       r'GNU LESSER GENERAL PUBLIC LICENSE'),
 ("MPL-2.0",    r'Mozilla Public License Version 2\.0'),
 ("ISC",        r'ISC License|Permission to use, copy, modify, and/or distribute'),
 ("Unlicense",  r'This is free and unencumbered software released into the public domain'),
 ("EUPL",       r'European Union Public Licence'),
 ("CC-BY",      r'Creative Commons Attribution'),
 ("CC0",        r'CC0 1\.0 Universal'),
 # --- CJK: familias declaradas en chino / japones / coreano ---
 ("MIT (zh)",       r'MIT\s*(?:许可|协议|授权|licen)'),
 ("Apache-2.0 (zh)", r'Apache\s*(?:许可证|协议|授权)\s*2\.0'),
 ("PROPIETARIA (zh)", r'保留所有权利|版权所有，?\s*侵权必究|禁止(?:商业|转载)'),
 ("PROPIETARIA (ja)", r'無断転載を禁じ|全ての権利を留保'),
 ("PROPIETARIA (ko)", r'모든 권리 보유'),
]

def raw(slug, rama, g):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, g)
    p = subprocess.run(["curl","-sL","--max-time","25","-w","\\n%{http_code}",url],
                       capture_output=True, text=True)
    if p.returncode != 0: return None, None
    t = p.stdout.rsplit("\n", 1)
    if len(t) != 2 or t[1].strip() != "200": return None, None
    return t[0], url

def familia(txt):
    for nom, rx in FAMILIAS:
        if re.search(rx, txt, re.I | re.S): return nom
    return None

def lee(slug):
    sondas = 0
    for rama in RAMAS:
        for g in GRAFIAS:
            sondas += 1
            t, url = raw(slug, rama, g)
            if t is None: continue
            b = t.encode("utf-8")
            return {"slug": slug, "concesion": familia(t) or "SIN FAMILIA RECONOCIDA",
                    "bytes": len(b), "huella": hashlib.sha256(b).hexdigest()[:12],
                    "ruta": "%s/%s" % (rama, g), "sondas": sondas,
                    "primeras": t.strip().replace("\n", " ")[:90]}
    return {"slug": slug, "concesion": "SIN CONCESION LEGIBLE", "sondas": sondas,
            "nota": "no existe o es privado (obligacion 82)"}

if __name__ == "__main__":
    out = [lee(s) for s in sys.argv[1:]]
    print(json.dumps(out, ensure_ascii=False, indent=1))
