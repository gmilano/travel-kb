#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion por BYTES -- pasada 95 (travel).

🔴 EL CAMPO `license` DE LA API ES UNA AFIRMACION DE TERCERO. En `retail` fue
erroneo en 2 de 11 filas, LAS DOS en direccion permisiva. Aqui se usa SOLO para
contrastar, nunca para publicar: la licencia se LEE DEL CUERPO del fichero.

`89-D9` de retail, comprado caro y aplicado: una sonda de CUATRO grafias casi
publica dos repos Apache-2.0 como sin licencia (`LICENCE` britanico, `COPYING`).
Aqui se barren 18 GRAFIAS x 2 RAMAS. Ausencia tras 36 intentos se escribe
"no se encontro fichero de concesion en 18 grafias x 2 ramas", JAMAS
"no tiene licencia" (obligacion 82).

Canal: `raw.githubusercontent.com` (200 verificado). `gh api repos/{slug}` es 403
en este entorno; `gh api search/repositories` SI funciona y da estrellas y
`pushed_at`. `curl -sI` es 403 desde hace 16 pasadas: se usa -o/-w.
"""
import subprocess, json, sys, re, os

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
           "LICENCE.txt", "license", "license.md", "license.txt", "COPYING",
           "COPYING.txt", "COPYRIGHT", "LICENSE-MIT", "LICENSE-APACHE",
           "LICENSE-2.0.txt", "NOTICE", "LICENSE.rst", "docs/LICENSE"]
RAMAS = ["main", "master"]

FAMILIAS = [
    ("Apache-2.0", [r'Apache License', r'Version 2\.0, January 2004']),
    ("MIT",        [r'MIT License|Permission is hereby granted, free of charge']),
    ("BSD-3",      [r'Redistribution and use in source and binary forms',
                    r'Neither the name of']),
    ("BSD-2",      [r'Redistribution and use in source and binary forms']),
    ("AGPL-3.0",   [r'GNU AFFERO GENERAL PUBLIC LICENSE']),
    ("GPL-3.0",    [r'GNU GENERAL PUBLIC LICENSE\s+Version 3']),
    ("GPL-2.0",    [r'GNU GENERAL PUBLIC LICENSE\s+Version 2']),
    ("LGPL-3.0",   [r'GNU LESSER GENERAL PUBLIC LICENSE\s+Version 3']),
    ("MPL-2.0",    [r'Mozilla Public License Version 2\.0']),
    ("CC0-1.0",    [r'CC0 1\.0|Creative Commons Zero']),
    ("CC-BY-4.0",  [r'Creative Commons Attribution 4\.0']),
    ("Unlicense",  [r'This is free and unencumbered software released into the public domain']),
    ("ISC",        [r'ISC License|Permission to use, copy, modify, and/or distribute']),
    ("EPL-2.0",    [r'Eclipse Public License - v 2\.0']),
    ("PROPIETARIA",[r'[Pp]roprietary|All [Rr]ights [Rr]eserved|PROPIETARIO|'
                    r'[Tt]odos los derechos reservados']),
]

def http(url, tope=400000):
    r = subprocess.run(["curl", "-sS", "-L", "--max-time", "25",
                        "--max-filesize", str(tope), "-o", "-",
                        "-w", "\n@@%{http_code}", url], capture_output=True, timeout=45)
    out = r.stdout
    j = out.rfind(b"\n@@")
    if j < 0: return 0, b""
    try: code = int(out[j+3:])
    except ValueError: code = 0
    return code, out[:j]

def existe(slug):
    r = subprocess.run(["git", "ls-remote", f"https://github.com/{slug}", "HEAD"],
                       capture_output=True, text=True, timeout=60)
    return r.returncode == 0 and bool(r.stdout.strip())

def meta(slug):
    r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories",
                        "-f", f"q=repo:{slug}", "-f", "per_page=1"],
                       capture_output=True, text=True, timeout=90)
    if r.returncode != 0: return None
    try: d = json.loads(r.stdout)
    except json.JSONDecodeError: return None
    if not isinstance(d, dict) or not d.get("items"): return None
    it = d["items"][0]
    lic = (it.get("license") or {})
    return {"stars": it.get("stargazers_count"), "pushed": (it.get("pushed_at") or "")[:10],
            "api_license": lic.get("spdx_id"), "desc": it.get("description"),
            "full": it.get("full_name")}

def familia(cuerpo):
    t = cuerpo.decode("utf-8", "replace")
    for nombre, pats in FAMILIAS:
        if all(re.search(p, t) for p in pats):
            return nombre
    return None

def concesion(slug):
    """Barre 18 grafias x 2 ramas. Devuelve (familia, ruta, bytes, intentos)."""
    intentos = 0
    for rama in RAMAS:
        for g in GRAFIAS:
            intentos += 1
            code, body = http(f"https://raw.githubusercontent.com/{slug}/{rama}/{g}")
            if code == 200 and body:
                f = familia(body)
                if f:
                    return f, f"{rama}:{g}", len(body), intentos
                return f"ILEGIBLE ({len(body)} B leidos)", f"{rama}:{g}", len(body), intentos
    return None, None, 0, intentos

SLUGS = [s for s in sys.argv[1:]] or []
print("=" * 112)
print("LECTOR DE CONCESION POR BYTES -- pasada 95. 18 grafias x 2 ramas, nunca el campo de la API")
print("=" * 112)
print(f"{'slug':<44}{'existe':<8}{'estrellas':>10}{'ultimo push':>13}  concesion LEIDA        (API dice)")
print("-" * 112)
filas = []
for slug in SLUGS:
    ex = existe(slug)
    if not ex:
        print(f"{slug:<44}{'NO':<8}{'-':>10}{'-':>13}  NO EXISTE O ES PRIVADO (obligacion 82)")
        filas.append({"slug": slug, "existe": False}); continue
    m = meta(slug) or {}
    fam, ruta, nb, it = concesion(slug)
    leida = fam or f"SIN FICHERO en {it} intentos"
    print(f"{slug:<44}{'SI':<8}{str(m.get('stars','?')):>10}{str(m.get('pushed','?')):>13}  "
          f"{leida:<22} ({m.get('api_license')})")
    if ruta: print(f"{'':<44}{'':<8}{'':>10}{'':>13}  via `{ruta}`, {nb:,} B")
    filas.append({"slug": slug, "existe": True, "stars": m.get("stars"),
                  "pushed": m.get("pushed"), "licencia_leida": fam, "ruta": ruta,
                  "bytes": nb, "api_license": m.get("api_license"),
                  "desc": m.get("desc")})
print("-" * 112)
viv = [f for f in filas if f.get("existe")]
print(f"  existen: {len(viv)} de {len(filas)}   |   con concesion LEIDA: "
      f"{sum(1 for f in viv if f.get('licencia_leida'))}")
disc = [f for f in viv if f.get("licencia_leida") and f.get("api_license")
        and f["api_license"] not in (f["licencia_leida"], "NOASSERTION")
        and not f["licencia_leida"].startswith(f["api_license"][:4])]
print(f"  🔴 DISCREPANCIAS entre el cuerpo leido y el campo de la API: {len(disc)}")
for f in disc:
    print(f"     {f['slug']}: cuerpo={f['licencia_leida']} API={f['api_license']}")
noas = [f for f in viv if f.get("api_license") == "NOASSERTION" and f.get("licencia_leida")]
print(f"  🔴 La API dice NOASSERTION y el cuerpo SI es legible: {len(noas)}")
for f in noas:
    print(f"     {f['slug']}: cuerpo={f['licencia_leida']} ({f['ruta']})")
json.dump(filas, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "pasada95_concesiones.json"), "w"),
          ensure_ascii=False, indent=1)
