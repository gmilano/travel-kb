#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion + huella de CUERPO — pasada 87 (travel).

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

NUEVO DE LA 87 -- obligacion 70 (de 86-D2): UN INSTRUMENTO SIN UN CASO DE PRUEBA
  POR FAMILIA NO ESTA VERIFICADO, ESTA SIN ESTRENAR. La 86 arreglo la confusion
  GPL-3.0/AGPL-3.0 y la controlo en dos direcciones, pero DEJO SIN ESTRENAR LAS
  OTRAS QUINCE FAMILIAS. Aqui el autotest va DENTRO del instrumento (obligacion
  69: una obligacion en prosa no cambia un instrumento) y el lector SALE CON
  CODIGO 1 si una sola familia falla, ANTES de tocar la red. Incluye el caso
  inverso de 89-D3 de retail (aviso BSD con "all rights reserved" -> BSD, no
  PROPIETARIO) y el de 86-D2 (cuerpo GPL-3.0 que cita AGPL -> GPL-3.0).
"""
import hashlib, re, subprocess, collections, sys

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "license.txt",
           "license.md", "LICENCE", "LICENCE.md", "LICENCE.txt", "COPYING",
           "COPYING.txt", "LICENSE-MIT", "LICENSE-APACHE", "NOTICE",
           "LICENSE.rst", "LICENCA", "LICENCA.md"]
RAMAS = ["main", "master"]

REPOS = [
    # --- candidatos nuevos de las CUATRO consultas globales mandadas (87-P9b) ---
    "yealexchen/flyai",
    "virajmishra1/wander-agent",
    "zero-to-mastery/travel-guide",
    "alibaba-flyai/flyai-skill",
    "michaelpersonal/trip-optimizer",
    "Danceiny/gotry",
    # --- el indice de agregador sirvio este y NO EXISTE (repite el 656 de la 86) ---
    "pydevcasts/travelai",
    # --- control POSITIVO pegado: concesion ya LEIDA, repo VIVO, SIN concesion ---
    "prhost/fnrh-sdk",
    # --- control POSITIVO pegado: huella MIT ya publicada por la 83/84 ---
    "rsornellas/cadastur-to-csv",
    # --- control inventado: debe salir NO EXISTE, nunca SIN CONCESION ---
    "zzz-noexiste/control-inventado-87",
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

# 87-D1 (NUEVO, y lo imprimio el autotest de la obligacion 70 en su PRIMERA
# ejecucion): el arreglo de la 86 resolvia el titulo como `t[:200]`, es decir
# DOSCIENTOS CARACTERES DE TEXTO CORRIDO. Eso funciona con el cuerpo REAL de
# GPL-3.0 -- donde la clausula 13 que cita a la AGPL cae miles de caracteres mas
# alla-- y FALLA con cualquier GPL-3.0 corta, resumida o con encabezado propio,
# porque entonces la cita de la AGPL entra en la ventana. => El arreglo de la 86
# no era ESTRUCTURAL, era DEPENDIENTE DE UN UMBRAL, y un umbral que nadie habia
# estrenado. Aqui el titulo es LO QUE UN TITULO ES: las dos primeras lineas no
# vacias del fichero, se llame como se llame el resto.
def titulo_de(texto):
    lineas = [l.strip() for l in texto.splitlines() if l.strip()]
    return " ".join(" ".join(lineas[:2]).lower().split())

def familia(texto):
    t = " ".join(texto.lower().split())
    titulo = titulo_de(texto)
    for nombre, marcas in FAMILIAS:
        campo = titulo if nombre in SOLO_TITULO else t
        if all(m in campo for m in marcas):
            return nombre
    return "DESCONOCIDA"

# --- OBLIGACION 70: UN CASO DE PRUEBA POR FAMILIA, DENTRO DEL INSTRUMENTO -----
# Cada fixture es un CUERPO sintetico minimo. Se exige que `familia()` devuelva
# la etiqueta esperada. Los dos ultimos son los casos INVERSOS que ya costaron
# un defecto a esta flota.
FIXTURES = [
 ("Apache-2.0", "Apache License\nVersion 2.0, January 2004\nhttp://www.apache.org/licenses/"),
 ("MIT", "MIT License\n\nCopyright (c) 2026 X\n\nPermission is hereby granted, free of charge, to any person"),
 ("MIT-sin-titulo", "Copyright 2026 X\n\nPermission is hereby granted, free of charge, to any person obtaining a copy"),
 ("UPL-1.0", "The Universal Permissive License (UPL), Version 1.0"),
 ("BSD-3", "Copyright (c) 2026 X. All rights reserved.\nRedistributions of source code must retain the above copyright notice.\nNeither the name of the copyright holder nor the names of its contributors"),
 ("BSD-2", "Copyright (c) 2026 X. All rights reserved.\nRedistributions of source code must retain the above copyright notice."),
 ("CC0-1.0", "CC0 1.0 Universal\n\nStatement of Purpose"),
 ("CC-BY-4.0", "Creative Commons Attribution 4.0 International Public License"),
 ("AGPL-3.0", "GNU AFFERO GENERAL PUBLIC LICENSE\nVersion 3, 19 November 2007"),
 ("GPL-3.0", "GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007\n\nclausula 13: Use with the GNU Affero General Public License."),
 # misma familia, forma REAL: la clausula 13 cae lejos del titulo. Dos formas de
 # la UNICA familia que ya produjo un defecto en esta flota (86-D2).
 ("GPL-3.0", "GNU GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007\n\n" + "Preamble. " * 80 + "13. Use with the GNU Affero General Public License."),
 ("GPL-2.0", "GNU GENERAL PUBLIC LICENSE\nVersion 2, June 1991"),
 ("LGPL-3.0", "GNU LESSER GENERAL PUBLIC LICENSE\nVersion 3, 29 June 2007"),
 ("MPL-2.0", "Mozilla Public License Version 2.0"),
 ("OLFL-1.3", "Open Logistics Foundation License\nVersion 1.3"),
 ("PROPIETARIO-es", "Software propietario. Todos los derechos reservados."),
 ("GPL-es", "Licencia Publica General de GNU, version 3"),
 ("GPL-pt", "Licenca Publica Geral GNU, versao 3"),
]

def autotest():
    print("=" * 104)
    print("AUTOTEST DE FAMILIAS (obligacion 70) -- se corre ANTES de tocar la red")
    print("=" * 104)
    fallos = []
    for esperada, cuerpo in FIXTURES:
        obtenida = familia(cuerpo)
        ok = obtenida == esperada
        if not ok:
            fallos.append((esperada, obtenida))
        print(f"  {'OK ' if ok else '*** ROJO'} {esperada:<16} -> {obtenida}")
    # los dos casos INVERSOS que costaron un defecto a esta flota
    print("  --- casos INVERSOS (las dos direcciones, obligacion 70) ---")
    inv = [
      ("89-D3 de retail: aviso BSD con 'all rights reserved' NO es PROPIETARIO",
       FIXTURES[4][1], "BSD-3"),
      ("86-D2: cuerpo GPL-3.0 que CITA la AGPL en su clausula 13 NO es AGPL-3.0",
       FIXTURES[9][1], "GPL-3.0"),
      ("86-D2 inverso: una AGPL de verdad SIGUE siendo AGPL-3.0",
       FIXTURES[8][1], "AGPL-3.0"),
    ]
    for etiqueta, cuerpo, esperada in inv:
        obtenida = familia(cuerpo)
        ok = obtenida == esperada
        if not ok:
            fallos.append((esperada, obtenida))
        print(f"  {'OK ' if ok else '*** ROJO'} {etiqueta}\n      -> {obtenida}")
    print("-" * 104)
    if fallos:
        print(f"*** {len(fallos)} FAMILIA/S MAL CLASIFICADA/S: {fallos}")
        print("*** El lector NO esta verificado. No se toca la red.")
        sys.exit(1)
    print(f"VERDE: {len(FIXTURES)} familias + {len(inv)} casos inversos. "
          "El lector esta ESTRENADO.\n")

autotest()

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
