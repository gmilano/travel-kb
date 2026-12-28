#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion + huella de CUERPO -- pasada 90 (travel).

HEREDA LA MAQUINARIA DE LA 88/89 SIN REESCRIBIRLA (no se reescribe un
instrumento que sirve): 20 grafias x 2 ramas, `existe()` de CUATRO estados,
huella de cuerpo con el copyright normalizado fuera, familias resueltas por
TITULO donde la familia GPL lo exige (86-D2 / 87-D1), y los autotests de
`familia()` y `existe()` con salida 1 ANTES de tocar la red.

LO QUE CAMBIA ES LA POBLACION, Y ES EL PLANO DE LA NOMINACION.
La 90 lee la concesion de LA INTERFAZ QUE MIRA A DOS SITIOS A LA VEZ: el plano
de los Puntos de Acceso Nacionales del `2017/1926`, donde el deber de transmitir
apunta HACIA ARRIBA (al Estado) y lo publicado sale HACIA AFUERA (al publico).
  (1) EL PLANO DE DOBLE DIRECCION -- NeTEx/SIRI/Transmodel/NAPCORE: la norma
      misma, sus PERFILES NACIONALES (Francia, Paises Bajos, Nordico, EPIP) y
      las pocas herramientas que existen.
  (2) LOS CONVERTIDORES -- la firma que `90-P1(b)` sella: codigo que TRADUCE del
      esquema obligado al voluntario, en las dos direcciones.
  (3) LOS DOS ARTEFACTOS DE ESTADO del candidato (b), ya abiertos por fichero
      en `compose/pasada90_sonda_ficheros.py`.

Obligacion 78: `search/repositories` NO PUEDE SOSTENER UNA AFIRMACION DE
   AUSENCIA. Aqui el indice solo ORDENA candidatos; la existencia la resuelve
   `git ls-remote` y la concesion se LEE AL CUERPO.
Obligacion 82: "no existe" se escribe NO-EXISTE-O-PRIVADO, y VACIO es un estado
   propio, distinto de MUERTO.
Obligacion 83: el autotest va en la funcion que sostiene las conclusiones.
Obligacion 87 / `Patron 106`: PUBLICADA, RECUPERABLE y CONCEDIDA son TRES
   predicados distintos -- y esta pasada mide un plano entero donde el tercero
   falla en masa.
Obligacion 25 / 62-L3: la red se toca DESPUES de que los autotests salgan verdes.
"""


import hashlib, re, subprocess, collections, sys

GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "license", "license.txt",
           "license.md", "LICENCE", "LICENCE.md", "LICENCE.txt", "COPYING",
           "COPYING.txt", "LICENSE-MIT", "LICENSE-APACHE", "NOTICE",
           "LICENSE.rst", "LICENCA", "LICENCA.md", "LICENSE-EUPL",
           "eupl-1.2.txt", "LICENSE.EUPL"]
RAMAS = ["main", "master"]

REPOS = [
    # ==== (1) EL PLANO DE DOBLE DIRECCION: la norma y sus PERFILES NACIONALES ==
    "TransmodelEcosystem/NeTEx",          # el estandar, 146* (leido por la 89)
    "TransmodelEcosystem/NeTEx-Profile-EPIP",  # 12*, el indice no da concesion
    "etalab/transport-profil-netex-fr",   # 27*, PERFIL FRANCES -- el Estado
    "etalab/netex-france-formation",      # 10*, formacion financiada por DGITM
    "BISONNL/NeTEx-NL",                   # 11*, perfil NEERLANDES
    "nick-knowles/NeTEx-XML",             # 10*, el indice dice NOASSERTION
    "oeg-upm/transmodel-ontology",        # 13*, ontologia Transmodel
    "entur/profile-examples",             # 18*, el indice dice CC-BY-4.0
    # ==== (2) LOS CONVERTIDORES: la firma que `90-P1(b)` sella ================
    "entur/netex-gtfs-converter-java",    # 13*, NeTEx -> GTFS
    "cefriel/convergo",                   # GTFS/GTFS-RT -> NeTEx/SIRI (inverso)
    "enroute-mobi/chouette-core",         # 18*, NeTEx/GTFS/Neptune
    "hove-io/transit_model",              # 74*, AGPL segun el indice
    # ==== herramienta NATIVA del esquema obligado =============================
    "entur/netex-java-model",             # 21*, bindings JAXB del XSD
    "entur/tiamat",                       # 26*, registro de paradas noruego
    "public-transport/european-transport-feeds",  # 60*, sin concesion en indice
    # ==== (3) LOS DOS ARTEFACTOS DE ESTADO del candidato (b) ==================
    "dbinfrago/openstation-docs",         # 39*, Apache-2.0 segun el indice
    "napcore-tools/web-awesome_napcore_tools",  # 8*, MIT segun el indice
    # ==== el plano VOLUNTARIO, para el contraste por el MISMO canal ===========
    "MobilityData/awesome-transit",       # el catalogo del plano voluntario
    "motis-project/motis",                # 666*, el mayor ON-PLANE de `netex`
    # --- control POSITIVO pegado: repo VIVO y SIN concesion, DECIMA pasada ----
    "prhost/fnrh-sdk",
    # --- control POSITIVO pegado: huella MIT ya publicada por la 83/84/87/88 --
    "rsornellas/cadastur-to-csv",
    # --- control inventado: debe salir NO-EXISTE-O-PRIVADO -------------------
    "zzz-noexiste/control-inventado-90",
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
    ("EUPL-1.2",   ["european union public licence"]),
    ("PROPIETARIO-es", ["todos los derechos reservados"]),
    ("GPL-es",     ["licencia publica general"]),
    ("GPL-pt",     ["licenca publica geral"]),
]

def existe(slug):
    """88-D1 / 88-D2: CUATRO estados, no dos -- y los modos de fallo se leen del
    CODIGO, que es estable, no del texto de stderr, que no lo es.

    MEDIDO en esta pasada, con los tres casos reales a la vista:
      rc=0 y >=1 ref                      -> VIVO
      rc=2 y sin refs (o rc=0 sin refs)   -> VACIO   (`Reciproker/sdep.gov.nl`)
      rc=128 `could not read Username`    -> NO-EXISTE-O-PRIVADO
      cualquier otra cosa                 -> ERROR-CANAL

    🔑 Y LA ETIQUETA DEL 128 ES DELIBERADAMENTE AMBIGUA: GitHub responde
    PIDIENDO CREDENCIALES tanto para un repositorio inexistente como para uno
    PRIVADO, para no filtrar la existencia de los privados. `git` traduce eso a
    *"could not read Username"*. Luego `git ls-remote` NO PUEDE, NI EN
    PRINCIPIO, distinguir "no existe" de "existe y no me dejan verlo", y esta KB
    lleva 18 pasadas publicando la primera lectura como si fuera un hecho.
    📌 88-D2: la primera version de este arreglo resolvia el estado por
    SUBCADENA de stderr (`not found`), y el control inventado -- que llevaba
    saliendo `NO EXISTE` desde la 85 -- paso a salir `FALLO DE CANAL`. Un
    arreglo que cambia el veredicto del control es un defecto nuevo, y lo
    imprimio el control en su PRIMERA ejecucion.
    """
    r = subprocess.run(["git", "ls-remote", f"https://github.com/{slug}"],
                       capture_output=True, text=True, timeout=60)
    refs = [l for l in (r.stdout or "").splitlines() if l.strip()]
    if r.returncode == 0:
        return "VIVO" if refs else "VACIO"
    if r.returncode == 2:
        return "VACIO"
    if r.returncode == 128:
        return "NO-EXISTE-O-PRIVADO"
    return "ERROR-CANAL"


def autotest_existe():
    """OBLIGACION 70 APLICADA A `existe()`, QUE ES LO QUE LA 87 NO HIZO.
    El autotest de la 87 cubria `familia()` -- 18 familias y 3 casos inversos --
    y DEJABA `existe()` SIN UN SOLO CASO. Por eso su modo de fallo ambiguo
    sobrevivio 18 pasadas: nadie lo estreno. Un caso por familia, con la red."""
    casos = [
        ("VIVO",                "nicolarigolli/affitti-brevi-italia"),
        ("VACIO",               "Reciproker/sdep.gov.nl"),
        ("NO-EXISTE-O-PRIVADO", "zzz-noexiste/control-inventado-90"),
    ]
    print("=" * 104)
    print("AUTOTEST DE `existe()` (obligacion 70, PRIMERA VEZ QUE SE LE APLICA)")
    print("=" * 104)
    fallos = []
    for esperado, slug in casos:
        got = existe(slug)
        ok = got == esperado
        if not ok:
            fallos.append((slug, esperado, got))
        print(f"  {'OK ' if ok else '*** ROJO'} {esperado:<22} {slug:<46} -> {got}")
    print("-" * 104)
    if fallos:
        print(f"*** {len(fallos)} ESTADO/S MAL RESUELTO/S: {fallos}")
        sys.exit(1)
    print("VERDE: los tres estados se distinguen. `existe()` esta ESTRENADO.\n")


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
 ("EUPL-1.2", "EUROPEAN UNION PUBLIC LICENCE v. 1.2\nEUPL (c) the European Union 2007, 2016"),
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
autotest_existe()

print(f"{'repo':<46}{'grafia':<14}{'fam':<14}{'fich':>7}{'cuerpo':>8}  huella_cuerpo")
print("-" * 104)
filas = []
no_permitido = collections.Counter()
for slug in REPOS:
    est = existe(slug)
    if est != "VIVO":
        nota = {"NO-EXISTE-O-PRIVADO": "NO EXISTE *O ES PRIVADO* (rc=128) -- GitHub no los distingue",
                "VACIO":       "EXISTE y esta VACIO (0 refs) -- NI muerto NI con codigo",
                "ERROR-CANAL": "FALLO DE CANAL -- NO es ausencia (obligacion 9)"}[est]
        print(f"{slug:<46}{nota}")
        filas.append((slug, None, est, 0, 0, None))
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
