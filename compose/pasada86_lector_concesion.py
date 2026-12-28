#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion + huella de CUERPO — pasada 86 (travel).

Lee el FICHERO DE CONCESION, no la insignia de GitHub (asercion de tercero;
`retail` 89 la midio mal en 2 de 11 filas, las dos en direccion PERMISIVA).

Obligacion 1 (nueva 56, de 84-D2): LA HUELLA SE TOMA DEL CUERPO, NUNCA DEL
  FICHERO. Se corta la linea de copyright ANTES de huellear: el fichero mide el
  TITULAR, el cuerpo mide el PERMISO.
Obligacion 9 (54): un lector debe distinguir NO ENCONTRADO de NO PERMITIDO.
  404 -> no encontrado en esa ruta (se sigue probando)
  403/401 -> NO PERMITIDO (politica de red del entorno; NO es ausencia)
  000 -> fallo de transporte (NO es ausencia)
Obligacion 11 / 89-D9 de retail: MUCHAS grafias y DOS ramas. `LICENCE`
  (britanica) y `COPYING` ya costaron dos falsos negativos en esta flota.
89-D3 de retail: resolver primero la FAMILIA NOMBRADA; si no, un aviso BSD con
  "all rights reserved" se clasifica PROPIETARIO, que es el error inverso.
89-D1 de retail: nunca `grep -c ... || echo 0`; aqui no se usa grep.
"""
import hashlib, re, subprocess, collections, sys

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "license.txt",
           "license.md", "LICENCE", "LICENCE.md", "LICENCE.txt", "COPYING",
           "COPYING.txt", "LICENSE-MIT", "LICENSE-APACHE", "NOTICE",
           "LICENSE.rst", "LICENCA", "LICENCA.md"]
RAMAS = ["main", "master"]

REPOS = [
    # --- el padron de Colombia (LATAM, MISMA region que Cadastur, dataset Socrata) ---
    "JEYFAR/datos-abiertos-rnt-mvc",
    "Guille1996/analisis-registro-nacional-turismo-rnt",
    "martincito306/rnt-turismo-bi",
    "LAX0509/prospeccion-datos-abiertos",
    "jerramirez1/proyectornt",
    "andreshenao14/RNT_Colombia",
    "desarrollador011/RegistroNacionaldeTurismo",
    "sebasarcilap-svg/RNT_Final_prediccion",
    # --- consumidor de una API OFICIAL de un padron obligado (Brasil, FNRH/MinTur) ---
    "prhost/fnrh-sdk",
    # --- el oficio de guia (86-P2) ---
    "drazen-citrus/tourist-guides-registry",
    # --- adyacencia de las consultas globales mandadas (86-P9b) ---
    "RajveerSingh-24/ai_travel_agent",
    # --- control POSITIVO: concesion ya LEIDA por la 85, debe reproducir su huella ---
    "rsornellas/cadastur-to-csv",
    # --- control inventado: debe salir NO ENCONTRADO en las 17x2 ---
    "zzz-noexiste/control-inventado-86",
]

FAMILIAS = [
    ("Apache-2.0", ["apache license", "version 2.0, january 2004"]),
    ("MIT",        ["mit license", "permission is hereby granted, free of charge"]),
    ("MIT-sin-titulo", ["permission is hereby granted, free of charge"]),
    ("UPL-1.0",    ["universal permissive license"]),
    ("BSD-3",      ["redistributions of source code must retain", "neither the name of"]),
    ("BSD-2",      ["redistributions of source code must retain"]),
    ("CC0-1.0",    ["cc0 1.0 universal"]),
    ("CC-BY-4.0",  ["creative commons attribution 4.0"]),
    ("AGPL-3.0",   ["gnu affero general public license"]),
    ("GPL-3.0",    ["gnu general public license", "version 3"]),
    ("GPL-2.0",    ["gnu general public license", "version 2"]),
    ("LGPL-3.0",   ["gnu lesser general public license"]),
    ("MPL-2.0",    ["mozilla public license"]),
    ("OLFL-1.3",   ["open logistics foundation license"]),
    ("PROPIETARIO-es", ["todos los derechos reservados"]),
    ("GPL-es",     ["licencia publica general"]),
    ("GPL-pt",     ["licenca publica geral"]),
]

def existe(slug):
    """obligacion 62 (85-D1) DENTRO del instrumento: `SIN CONCESION` y `NO EXISTE`
    daban la MISMA salida en la 85 y en la primera version de la 86. Se separan
    aqui, no en un paso externo que un lector futuro puede omitir."""
    r = subprocess.run(["git", "ls-remote", "--exit-code",
                        f"https://github.com/{slug}", "HEAD"],
                       capture_output=True, text=True, timeout=60)
    return r.returncode == 0

def fetch(u):
    p = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", u],
                       capture_output=True, text=True, timeout=40)
    code = int(p.stdout.strip()) if p.stdout.strip().isdigit() else 0
    if code != 200:
        return code, ""
    p2 = subprocess.run(["curl", "-s", u], capture_output=True, text=True, timeout=40)
    return 200, p2.stdout

RE_CR = re.compile(r'^\s*(copyright|\(c\)|©).*$', re.I | re.M)

# 86-D2: `GNU Affero General Public License` aparece LITERALMENTE dentro del
# cuerpo de GPL-3.0 (clausula 13, permiso de enlace con AGPL). Resolver por
# subcadena en TODO el cuerpo clasifico GPL-3.0 como AGPL-3.0, en direccion
# RESTRICTIVA -- el inverso exacto de 89-D3 de retail. Las familias de la
# familia GPL se resuelven por el TITULO; las demas, por el cuerpo.
SOLO_TITULO = {"AGPL-3.0", "GPL-3.0", "GPL-2.0", "LGPL-3.0", "GPL-es", "GPL-pt"}

def familia(texto):
    t = " ".join(texto.lower().split())
    titulo = t[:200]
    for nombre, marcas in FAMILIAS:
        campo = titulo if nombre in SOLO_TITULO else t
        if all(m in campo for m in marcas):
            return nombre
    return "DESCONOCIDA"

print(f"{'repo':<46}{'grafia':<14}{'fam':<14}{'fich':>7}{'cuerpo':>8}  huella_cuerpo")
print("-" * 104)
filas = []
no_permitido = collections.Counter()
for slug in REPOS:
    if not existe(slug):
        print(f"{slug:<46}NO EXISTE (git ls-remote) -- NO es 'sin concesion'")
        filas.append((slug, None, "NO-EXISTE", 0, 0, None))
        continue
    hallado = None
    codigos = collections.Counter()
    for r in RAMAS:
        for g in GRAFIAS:
            c, t = fetch(f"https://raw.githubusercontent.com/{slug}/{r}/{g}")
            codigos[c] += 1
            if c == 200 and t.strip():
                hallado = (g, r, t)
                break
        if hallado:
            break
    if not hallado:
        # obligacion 9: separar NO ENCONTRADO de NO PERMITIDO
        perm = codigos.get(403, 0) + codigos.get(401, 0)
        tr = codigos.get(0, 0)
        if perm:
            no_permitido[slug] = perm
            ver = f"NO PERMITIDO ({perm}x403/401)"
        elif tr:
            ver = f"FALLO DE TRANSPORTE ({tr}x000) -- NO es ausencia"
        else:
            ver = f"SIN CONCESION ({codigos.get(404,0)}x404 en {len(GRAFIAS)}x{len(RAMAS)}) -- ausencia AFIRMABLE"
        print(f"{slug:<46}{ver}")
        filas.append((slug, None, "SIN-CONCESION", 0, 0, None))
        continue
    g, r, body = hallado
    total = len(body.encode())
    cuerpo_sin = RE_CR.sub("", body)
    cuerpo_b = len(re.sub(r'\n{2,}', '\n', cuerpo_sin).strip().encode())
    norm = " ".join(cuerpo_sin.lower().split()).encode()
    hp = hashlib.sha256(norm).hexdigest()[:12]
    fam = familia(body)
    print(f"{slug:<46}{g:<14}{fam:<14}{total:>7}{cuerpo_b:>8}  {hp}")
    filas.append((slug, g, fam, total, cuerpo_b, hp))

print("-" * 104)
print("\nAGRUPADO POR HUELLA DEL CUERPO (el permiso), no del fichero (el titular):")
gr = collections.defaultdict(list)
for slug, g, fam, total, cb, hp in filas:
    if hp:
        gr[(fam, hp)].append((slug, total, cb))
for (fam, hp), m in sorted(gr.items(), key=lambda x: -len(x[1])):
    print(f"  {fam:<12} huella {hp}  n={len(m)}  cuerpo={sorted({cb for _,_,cb in m})} B")
    for slug, total, cb in m:
        print(f"      {slug}  (fichero {total} B)")

print("\nCONTRASTE con las constantes ya publicadas por esta KB:")
print("  pasada 83: MIT cuerpo 1.038 B, huella 0cf21bdfd196, n=7")
print("  pasada 84: MIT cuerpo 1.032/1.036 B, huella 69539425723b, n=8")
vistas = {hp for _, _, _, _, _, hp in filas if hp}
for ref, etiqueta in [("0cf21bdfd196", "pasada 83"), ("69539425723b", "pasada 84")]:
    print(f"  ?se reproduce {ref} ({etiqueta})? {'SI' if ref in vistas else 'NO'}")
print(f"\nNO PERMITIDO (403/401), que NO es ausencia: {dict(no_permitido) or 'ninguno'}")
