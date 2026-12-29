#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificacion de candidatos de la pasada 118 (travel). TRES canales por repositorio:

  1. `git ls-remote`  -> EXISTE / NO EXISTE                (117-D5 / Patron 211: es el
                         unico canal que separa «existe pero no indexado» de «no existe»;
                         `search/repositories` devuelve 422 para los dos)
  2. `gh api search/repositories` -> estrellas, `pushed_at`, lenguaje, y el campo
                         `license.spdx_id`, QUE NO SE CREE (Patron 204: fallo en las dos
                         direcciones en 2 de 11 filas de `retail` 89)
  3. `raw.githubusercontent.com` -> LA CONCESION, LEIDA DEL FICHERO, con ruta y bytes
                         (Patron 173)

Grafias del fichero de concesion: 89-D9 de `retail` costo dos Apache-2.0 por sondear
solo cuatro. Aqui van 16 x 2 ramas, incluida la grafia BRITANICA `LICENCE` y `COPYING`.
118-D3: la familia se resuelve con FRONTERA DE PALABRA -- `MIT` es subcadena de
`transmit`, `limited` y `permitted`, y el error va en direccion PERMISIVA.
"""
import json, re, subprocess, sys

CANDIDATOS = json.load(open(sys.argv[1], encoding="utf-8"))
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "LICENCE.txt",
           "license", "license.md", "license.txt", "licence", "COPYING", "COPYING.md",
           "LICENSE-MIT", "LICENSE-APACHE", "MIT-LICENSE", "NOTICE"]
RAMAS = ["main", "master"]
FAMILIAS = [("Apache-2.0", r'Apache License[\s\S]{0,80}Version 2\.0'), ("MIT", r'\bMIT License\b|Permission is hereby granted, free of charge'),
            ("GPL-3.0", r'GNU GENERAL PUBLIC LICENSE[\s\S]{0,60}Version 3'),
            ("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC LICENSE'),
            ("LGPL", r'GNU LESSER GENERAL PUBLIC LICENSE'),
            ("GPL-2.0", r'GNU GENERAL PUBLIC LICENSE[\s\S]{0,60}Version 2'),
            ("BSD-3-Clause", r'Redistribution and use in source and binary forms[\s\S]{0,2000}name of the copyright holder'),
            ("BSD-2-Clause", r'Redistribution and use in source and binary forms'),
            ("ISC", r'\bISC License\b'), ("MPL-2.0", r'Mozilla Public License Version 2\.0'),
            ("CC-BY", r'Creative Commons Attribution'), ("Unlicense", r'\bThis is free and unencumbered software\b'),
            ("PolyForm", r'PolyForm'), ("Elastic-2.0", r'Elastic License'),
            ("BUSL", r'Business Source License'), ("UNLICENSED", r'"license"\s*:\s*"UNLICENSED"')]
RE_COPY = re.compile(r'Copyright\s*(?:\(c\)|\u00a9)?\s*((?:19|20)\d{2}[^\n]{0,80})', re.I)

def http(url):
    p = subprocess.run(["curl", "-s", "-o", "/tmp/p118_v", "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    try: b = open("/tmp/p118_v", "rb").read()
    except OSError: b = b""
    return p.stdout.strip(), b

def vive(slug):
    p = subprocess.run(["git", "ls-remote", f"https://github.com/{slug}", "HEAD"],
                       capture_output=True, text=True, timeout=90)
    return p.returncode == 0 and bool(p.stdout.strip())

def meta(slug):
    p = subprocess.run(["gh", "api", "-X", "GET", "search/repositories", "-f", f"q=repo:{slug}",
                        "--jq", '.items[0] | {stars:.stargazers_count, pushed:.pushed_at, lang:.language, spdx:(.license.spdx_id//"NULL"), desc:.description}'],
                       capture_output=True, text=True)
    try: return json.loads(p.stdout) if p.stdout.strip() else {"error": (p.stderr or "")[:160]}
    except json.JSONDecodeError: return {"error": (p.stdout + p.stderr)[:160]}

# CONTROL DEL OPERADOR (obligacion 140), los DOS sentidos, ANTES del primer candidato
CONTROL = {
 "ls_remote_positivo_felixsastre": vive("felixsastre/typeb-reader"),
 "ls_remote_negativo_inventado":   vive("gmilano/no-such-repo-118-xxtex"),
 "familia_positiva_MIT":  next((n for n, p in FAMILIAS if re.search(p, "MIT License\n\nCopyright (c) 2026 X")), None),
 "familia_negativa_transmit": next((n for n, p in FAMILIAS if re.search(p, "you may transmit permitted limited copies")), None),
 "raw_negativo_404": http("https://raw.githubusercontent.com/gmilano/no-such-repo-118-xxtex/main/LICENSE")[0],
}

res = {}
for slug in CANDIDATOS:
    r = {"existe_por_ls_remote": vive(slug), "metadatos_API": meta(slug), "concesiones": [], "404s": 0}
    if r["existe_por_ls_remote"]:
        for rama in RAMAS:
            for g in GRAFIAS:
                code, b = http(f"https://raw.githubusercontent.com/{slug}/{rama}/{g}")
                if code == "200" and b.strip():
                    t = b.decode("utf-8", "replace")
                    fam = next((n for n, p in FAMILIAS if re.search(p, t)), None)
                    m = RE_COPY.search(t[:1200])
                    r["concesiones"].append({"ruta": f"{rama}/{g}", "bytes": len(b),
                                             "familia": fam, "titular": m.group(1).strip() if m else None})
                else:
                    r["404s"] += 1
    r["rutas_sondeadas"] = len(GRAFIAS) * len(RAMAS)
    # 117-D2: `main` y `master` pueden apuntar al mismo commit => se declara el duplicado
    bytes_vistos = [c["bytes"] for c in r["concesiones"]]
    r["ficheros_distintos_por_bytes"] = len(set(bytes_vistos))
    r["CONCESION"] = (r["concesiones"][0]["familia"] if r["concesiones"] else "NINGUNA EN %d RUTAS" % r["rutas_sondeadas"])
    res[slug] = r

print(json.dumps({"CONTROL_DEL_OPERADOR": CONTROL, "CANDIDATOS": res}, ensure_ascii=False, indent=1))
