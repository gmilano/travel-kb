#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""123-P3 (travel). Nominacion 4 de la 122: dar una categoria a la licencia ARTESANAL.

Sobre los 10 slugs `PolyForm` del estrato de 122-M3.
Cota sellada: >= 3 traen un fichero de concesion cuya LINEA DE TITULO no nombra
ninguna familia conocida (licencia escrita por su autor).

Rama por defecto resuelta con `git ls-remote --symref` (NO con gh api repos/{slug},
que devuelve HTTP 403 en esta sesion). Leccion 120/121: sondear solo `main` deja
ciegos a los repos `master`, y un 404 es indistinguible de "sin concesion".
Leccion 89-D9: se barren las grafias britanicas y COPYING.
"""
import json, re, subprocess, urllib.request, urllib.error

SLUGS = ["Jxck-S/plane-notify","MikkoParkkola/trvl","cgarza880615/erp-agencia-viajes",
         "ctoldigital/axuse","jeangnc/us-visa-bot","majidkabir/Carbonara",
         "majidkabir/Sootcase","mater1996/travel-planning",
         "sepehr071/iran-insurance-mcp","sepehr071/snapptrip-mcp"]

GRAFIAS = ["LICENSE","LICENSE.md","LICENSE.txt","LICENSE.TXT","LICENCE","LICENCE.md",
           "LICENCE.txt","license","license.md","license.txt","licence","licence.md",
           "COPYING","COPYING.txt","COPYING.LESSER","LICENSE.rst","LICENSE-MIT",
           "LICENSE.APACHE","NOTICE","LICENSE-NC.md","LICENSE_NONCOMMERCIAL.md"]

# Familias RECONOCIBLES por su linea de titulo (lista cerrada, declarada).
FAMILIAS = [
 ("MIT", r'\bMIT Licen[cs]e\b'), ("Apache-2.0", r'Apache Licen[cs]e'),
 ("BSD", r'\bBSD\b.*Licen[cs]e|Redistribution and use in source'),
 ("GPL-3.0", r'GNU GENERAL PUBLIC LICENSE'), ("AGPL-3.0", r'GNU AFFERO'),
 ("LGPL", r'GNU LESSER'), ("MPL-2.0", r'Mozilla Public Licen[cs]e'),
 ("ISC", r'\bISC Licen[cs]e\b'), ("EPL", r'Eclipse Public Licen[cs]e'),
 ("OSL", r'Open Software Licen[cs]e'), ("AFL", r'Academic Free Licen[cs]e'),
 ("EUPL", r'EUROPEAN UNION PUBLIC LICEN[CS]E'), ("Unlicense", r'\bUnlicense\b'),
 ("CC", r'Creative Commons'), ("Elastic", r'Elastic Licen[cs]e'),
 ("BSL", r'Business Source Licen[cs]e'), ("SSPL", r'Server Side Public Licen[cs]e'),
 ("PolyForm", r'PolyForm'), ("Zlib", r'\bzlib\b'),
]

def rama(slug):
    r = subprocess.run(["git","ls-remote","--symref","https://github.com/%s"%slug,"HEAD"],
                       capture_output=True, text=True, timeout=90)
    m = re.search(r'ref:\s+refs/heads/(\S+)\s+HEAD', r.stdout)
    return m.group(1) if m else None

def leer(slug, br, g):
    url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, br, g)
    try:
        with urllib.request.urlopen(url, timeout=45) as f:
            return f.read().decode("utf-8","replace")
    except Exception:
        return None

res, artesanal, sin_fichero, no_resuelve = {}, [], [], []
for s in SLUGS:
    br = rama(s)
    if br is None:
        no_resuelve.append(s); res[s] = {"rama": None, "estado": "NO_RESUELVE_ls_remote"}; continue
    hallado = None
    for g in GRAFIAS:
        c = leer(s, br, g)
        if c and c.strip():
            hallado = (g, c); break
    if not hallado:
        sin_fichero.append(s)
        res[s] = {"rama": br, "estado": "SIN_FICHERO_en_%d_grafias" % len(GRAFIAS)}
        continue
    g, cuerpo = hallado
    titulo = next((l.strip() for l in cuerpo.split("\n") if l.strip()), "")[:160]
    fam = [n for n, p in FAMILIAS if re.search(p, titulo, re.I)]
    # si el titulo no nombra familia, mirar los primeros 600 chars antes de declarar artesanal
    fam_cuerpo = [n for n, p in FAMILIAS if re.search(p, cuerpo[:600], re.I)]
    es_art = (not fam)
    if es_art: artesanal.append(s)
    res[s] = {"rama": br, "fichero": g, "bytes": len(cuerpo), "titulo": titulo,
              "familia_en_TITULO": fam, "familia_en_600_chars": fam_cuerpo,
              "ARTESANAL": es_art}

sal = {"instrumento":"123-P3 (nominacion 4: la licencia artesanal)",
 "denominador": len(SLUGS), "rama_por": "git ls-remote --symref (gh api repos/{slug} = 403)",
 "n_ARTESANAL": len(artesanal), "ARTESANAL": artesanal,
 "n_SIN_FICHERO": len(sin_fichero), "SIN_FICHERO": sin_fichero,
 "n_NO_RESUELVE": len(no_resuelve), "NO_RESUELVE": no_resuelve,
 "bar": 3, "veredicto": "ACIERTO" if len(artesanal) >= 3 else "REFUTADA",
 "detalle": res}
print(json.dumps(sal, ensure_ascii=False, indent=1))
