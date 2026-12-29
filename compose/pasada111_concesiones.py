#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de CONCESION de la pasada 111 (travel). CON RED (raw.githubusercontent.com).

`110-D9` / `retail 89-D9`: un barrido de pocos nombres publica un Apache-2.0 como "sin
concesion". `openTdataCH/ojp-adapter` manda su Apache-2.0 en `LICENCE` (con C, britanico).
=> 22 NOMBRES x 2 RAMAS = 44 rutas por repo, desde el primer repo y sin excepcion.
Obligacion 82: lo que no se alcanza se DECLARA; ausencia de FICHERO no es ausencia de
DECLARACION (`retail 89`: una insignia de README es un cuarto canal).
"""
import json, re, subprocess, sys, os

NOMBRES = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt",
           "License","License.md","License.txt","license","license.md","license.txt",
           "COPYING","COPYING.txt","COPYRIGHT","NOTICE","LICENSE-MIT","LICENSE-APACHE",
           "LICENSE.rst","docs/LICENSE","LICENSE.MIT","MIT-LICENSE"]
assert len(NOMBRES) == 22, len(NOMBRES)
RAMAS = ["main","master"]

FAMILIAS = [
    ("Apache-2.0", [r"apache license", r"version 2\.0, january 2004"]),
    ("MIT",        [r"permission is hereby granted, free of charge"]),
    ("BSD-3-Clause",[r"redistribution and use in source and binary forms", r"neither the name"]),
    ("BSD-2-Clause",[r"redistribution and use in source and binary forms"]),
    ("ISC",        [r"permission to use, copy, modify, and/or distribute"]),
    ("GPL-3.0",    [r"gnu general public license\s*\n?\s*version 3"]),
    ("AGPL-3.0",   [r"gnu affero general public license"]),
    ("LGPL",       [r"gnu lesser general public license"]),
    ("MPL-2.0",    [r"mozilla public license version 2\.0"]),
    ("EUPL",       [r"european union public licence"]),
    ("Unlicense",  [r"this is free and unencumbered software released into the public domain"]),
    ("CC0",        [r"creative commons.{0,40}cc0"]),
    ("CC-BY",      [r"creative commons attribution"]),
    ("PROPIETARIO",[r"all rights reserved\.?\s*$", r"proprietary", r"commercial software"]),
]

def raw(slug, rama, nombre):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"
    p = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}",url],
                       capture_output=True, text=True, timeout=60)
    if p.stdout.strip() != "200":
        return None
    p = subprocess.run(["curl","-s",url], capture_output=True, text=True, timeout=60)
    return p.stdout

def familia(txt):
    t = (txt or "").lower()
    for nom, pats in FAMILIAS:
        if all(re.search(x, t, re.S | re.M) for x in pats):
            return nom
    return "DESCONOCIDA"

def concesion(slug):
    for rama in RAMAS:
        for nombre in NOMBRES:
            txt = raw(slug, rama, nombre)
            if txt is None:
                continue
            fam = familia(txt)
            titulo = next((l.strip() for l in txt.splitlines() if l.strip()), "")[:120]
            return {"slug": slug, "ruta": f"{rama}/{nombre}", "familia": fam,
                    "bytes": len(txt.encode()), "titulo": titulo,
                    "rutas_probadas_hasta_el_hallazgo": True}
    return {"slug": slug, "ruta": None, "familia": "SIN CONCESION EN 44 RUTAS",
            "bytes": 0, "titulo": "", "rutas_probadas_hasta_el_hallazgo": False}

if __name__ == "__main__":
    slugs = sys.argv[1:]
    if not slugs:
        d = json.load(open("compose/pasada111_canal_resultado.json", encoding="utf-8"))
        slugs = [c["slug"] for c in d["candidatos"] if c.get("vive")]
    print(f"=== lector de concesion: {len(slugs)} repos x {len(NOMBRES)} nombres x {len(RAMAS)} ramas "
          f"= {len(NOMBRES)*len(RAMAS)} rutas por repo")
    res = []
    for s in slugs:
        r = concesion(s)
        res.append(r)
        print(f"  {r['familia']:<24} {s:<42} {r['ruta'] or '-':<22} {r['bytes']:>7}B  {r['titulo'][:60]}")
    sal = "compose/pasada111_concesiones.json"
    json.dump({"nombres": NOMBRES, "ramas": RAMAS, "rutas_por_repo": len(NOMBRES)*len(RAMAS),
               "lecturas": res}, open(sal,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"  escrito {sal}")
