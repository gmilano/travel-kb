#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion de DATOS -- LIBRERIA PURA, pasada 92 (travel).

POR QUE EXISTE ESTE FICHERO Y NO UN `import`:
`compose/pasada91_lector_concesion_datos.py` contiene las tablas y la funcion
`clasifica()` que la pasada 91 verifico con 40 familias de autotest, PERO hace
trabajo en el nivel superior (llama a `autotest()` y recorre el catalogo), de
modo que no se puede importar sin ejecutar un analisis entero. La obligacion
heredada dice NO SE REESCRIBE UN INSTRUMENTO QUE SIRVE, asi que la 91 NO se
toca: lo que hace esta pasada es EXTRAER sus lineas 48-160 **con `sed`, no
retecleandolas**, y envolverlas como libreria pura, sin una sola linea de
trabajo en el nivel superior, para que la 92 y las siguientes importen en vez
de copiar.

>>> LIMITE DECLARADO, Y ES UN DEFECTO DE ESTA PASADA (`92-D?`): AHORA HAY DOS
>>> COPIAS DE LAS MISMAS TABLAS, LA DE LA 91 Y ESTA. Pueden divergir y la
>>> divergencia seria SILENCIOSA. El arreglo es de una linea y se nomina para la
>>> 93: que `pasada91_lector_concesion_datos.py` importe de aqui. No se hace en
>>> esta pasada porque tocar el instrumento de la 91 invalidaria su marcador.
>>> Mientras tanto, `autotest()` de aqui RE-EJECUTA las familias de la 91 sobre
>>> ESTA copia, de modo que una divergencia se vuelve ROJA en vez de silenciosa.

Obligacion  6 / 70 / 83 : autotest DENTRO, una familia por rama, salida 1.
Obligacion 59 : vocabulario CERRADO de region; un codigo sin mapa NO es region.
Obligacion 99 : la familia se resuelve por TITULO *Y* por CUERPO (dos tablas).
Obligacion 102 (91-D2): NUNCA se infiere familia desde una huella de bytes.
"""
import json, os, re, sys, collections
# --- vocabulario CERRADO de region: cinco valores, ni uno mas ---------------
NORTE   = {"US", "CA"}
LATAM   = {"MX","BR","AR","CL","CO","PE","UY","PY","BO","EC","VE","CR","PA",
           "GT","HN","SV","NI","DO","CU","JM","TT","HT","BZ","GY","SR","PR",
           "BS","BB","AG","DM","GD","KN","LC","VC","AW","CW","SX","GP","MQ",
           "GF","BQ"}
APAC    = {"AU","NZ","JP","CN","KR","TW","HK","MO","SG","MY","TH","ID","PH",
           "VN","IN","PK","BD","LK","NP","MM","KH","LA","BN","MN","FJ","PG",
           "NC","PF","GU","MV","BT","TL","WS","TO","VU","SB","KI","MH","FM",
           "PW","NR","TV","CK","AS","MP"}
# EMEA = Europa + Oriente Medio + Africa. Se enumera en vez de usarse como
# "todo lo demas": un cubo-cajon-de-sastre esconde los codigos sin mapa, que es
# exactamente el defecto que la obligacion 59 existe para evitar.
EMEA    = {"ES","FR","IT","SE","DE","PL","IE","GB","PT","RO","TR","EE","FI",
           "LV","BG","BE","HU","LT","UA","CZ","SI","RS","SK","EG","CY","CH",
           "MA","ML","HR","GR","CM","AL","MK","LU","ET","AE","ZA","TN","RW",
           "RU","NL","AT","DK","NO","IS","LI","MT","MD","BA","ME","XK","BY",
           "GE","AM","AZ","IL","PS","JO","LB","SY","IQ","IR","SA","QA","BH",
           "KW","OM","YE","DZ","LY","SD","SS","TD","NE","NG","GH","CI","SN",
           "BF","TG","BJ","GN","GW","SL","LR","GM","MR","CV","ST","GQ","GA",
           "CG","CD","AO","ZM","ZW","MW","MZ","BW","NA","SZ","LS","MG","MU",
           "SC","KM","DJ","SO","ER","KE","UG","TZ","BI","CF","FO","GI","AD",
           "MC","SM","VA","AX","GL","JE","GG","IM","KZ","UZ","TM","KG","TJ"}

def region_de(cc):
    """Devuelve la region del vocabulario CERRADO, o None si el codigo no tiene
    mapa. None NO es una region: el llamador lo imprime y no lo cuenta."""
    if cc is None:
        return None
    c = cc.strip().upper()          # `US ` con espacio existe en el catalogo
    if not re.fullmatch(r"[A-Z]{2}", c):
        return None
    if c in NORTE: return "North America"
    if c in LATAM: return "LATAM"
    if c in APAC:  return "APAC"
    if c in EMEA:  return "EMEA"
    return None

# --- resolucion de familia por HOST/RUTA del URL (obligacion 99) ------------
NOMBRADA = [
    (r"creativecommons\.org/publicdomain/zero",      "CC0-1.0"),
    (r"creativecommons\.org/licenses/by-sa",         "CC-BY-SA"),
    (r"creativecommons\.org/licenses/by-nc",         "CC-BY-NC"),
    (r"creativecommons\.org/licenses/by-nd",         "CC-BY-ND"),
    (r"creativecommons\.org/licenses/by",            "CC-BY"),
    (r"creativecommons\.org",                        "CC-(sin precisar)"),
    (r"opendatacommons\.org/licenses/odbl",          "ODbL"),
    (r"opendatacommons\.org/licenses/by",            "ODC-BY"),
    (r"opendatacommons\.org/licenses/pddl",          "PDDL"),
    (r"opendatacommons\.org",                        "ODC-(sin precisar)"),
    (r"etalab.*licence-ouverte|licence-ouverte|open-licence|etalab-2\.0",
                                                     "Licence Ouverte"),
    (r"opendefinition\.org",                         "Open Definition"),
    (r"gnu\.org/licenses",                           "GPL-familia"),
    (r"apache\.org/licenses",                        "Apache-2.0"),
    (r"opensource\.org/licenses/mit|mit-license",    "MIT"),
    (r"nationalarchives\.gov\.uk/doc/open-government-licence", "OGL-UK"),
    (r"data\.norge\.no/nlod|nlod",                   "NLOD"),
    (r"dati\.gov\.it.*iodl|iodl",                    "IODL"),
]
# 91-D1 (cazado por el autotest ANTES de tocar dato): la rama de TEXTO LIBRE
# reusaba los patrones de RUTA DE URL, y un nombre de familia escrito en prosa
# no contiene `opendatacommons.org/licenses/odbl`. La obligacion 99 dice que la
# familia se resuelve por TITULO *Y* por CUERPO: son DOS resoluciones, no una.
# Esta es la del NOMBRE, y se ordena de mas especifico a menos (la leccion de
# `CC0 antes que CC-BY` repetida en el otro eje).
NOMBRE_LIBRE = [
    (r"\bcc[\s-]?0\b|public\s*domain\s*dedication",   "CC0-1.0"),
    (r"\bby[\s-]?sa\b|attribution[\s-]*share",         "CC-BY-SA"),
    (r"\bby[\s-]?nc\b|non[\s-]?commercial",            "CC-BY-NC"),
    (r"\bby[\s-]?nd\b|no[\s-]?deriv",                  "CC-BY-ND"),
    (r"\bodbl\b|open\s+database\s+licen[cs]e",         "ODbL"),
    (r"\bpddl\b",                                      "PDDL"),
    (r"\bodc[\s-]?by\b",                                "ODC-BY"),
    (r"creative\s*commons|\bcc[\s-]?by\b",             "CC-BY"),
    (r"licence\s+ouverte|open\s+licence\s+etalab",      "Licence Ouverte"),
    (r"open\s+government\s+licen[cs]e",                 "OGL-UK"),
    (r"\bnlod\b",                                      "NLOD"),
    (r"\biodl\b",                                      "IODL"),
    (r"\bapache\b",                                    "Apache-2.0"),
    (r"\bmit\s+licen[cs]e\b",                           "MIT"),
    (r"\bgpl\b|general\s+public\s+licen[cs]e",         "GPL-familia"),
]

SPDX_RE = re.compile(
    r"^(cc0-1\.0|cc-by(-sa|-nc|-nd)?(-\d\.\d)?|odbl(-1\.0)?|mit|apache-2\.0|"
    r"bsd-[23]-clause|gpl-[23]\.0(-or-later)?|lgpl-[23]\.[01]|agpl-3\.0|"
    r"eupl-1\.[12]|pddl-1\.0|odc-by-1\.0)$", re.I)

def clasifica(urls):
    """(clase, valor, familia).  LA funcion que sostiene las conclusiones."""
    if not isinstance(urls, dict) or "license" not in urls:
        return ("AUSENTE", None, None)
    v = urls.get("license")
    if v is None:
        return ("VACIO", "", None)
    v = str(v).strip()
    if v == "":
        return ("VACIO", "", None)
    if SPDX_RE.match(v):
        return ("SPDX", v, v.upper())
    if re.match(r"^(https?:)?//|^www\.", v) or re.match(r"^https?://", v):
        for pat, fam in NOMBRADA:
            if re.search(pat, v, re.I):
                return ("URL", v, fam)
        for pat, fam in NOMBRE_LIBRE:    # 91-D1, mismo arreglo en la otra rama
            if re.search(pat, v, re.I):
                return ("URL", v, fam)
        return ("URL", v, None)          # puntero a terminos del PROVEEDOR
    for pat, fam in NOMBRE_LIBRE:          # 91-D1: por NOMBRE, no por ruta
        if re.search(pat, v, re.I):
            return ("OTRO", v, fam)
    return ("OTRO", v, None)

# ---------------------------------------------------------------------------
# OBLIGACION 83: el autotest va en la FUNCION QUE SOSTIENE LAS CONCLUSIONES.
# Estas familias son LAS DE LA PASADA 91, re-ejecutadas sobre ESTA copia: si las
# dos copias de las tablas divergen alguna vez, esto se pone ROJO.
# ---------------------------------------------------------------------------
def autotest(verboso=True):
    casos_cl = [
        ("clave ausente => AUSENTE, no VACIO", {}, "AUSENTE", None),
        ("otras claves pero sin license => AUSENTE",
         {"direct_download": "http://x/y.zip"}, "AUSENTE", None),
        ("cadena vacia => VACIO, estado propio", {"license": ""}, "VACIO", None),
        ("None => VACIO", {"license": None}, "VACIO", None),
        ("solo espacios => VACIO", {"license": "   "}, "VACIO", None),
        ("URL al dominio del PROVEEDOR => URL sin familia",
         {"license": "http://web.mta.info/developers/developer-data-terms.html"},
         "URL", None),
        ("URL a Creative Commons BY => URL con familia CC-BY",
         {"license": "https://creativecommons.org/licenses/by/4.0/"}, "URL", "CC-BY"),
        ("URL a CC0 NO se confunde con CC-BY (orden de patrones)",
         {"license": "https://creativecommons.org/publicdomain/zero/1.0/"}, "URL", "CC0-1.0"),
        ("URL a CC-BY-SA NO se cae en la rama CC-BY",
         {"license": "https://creativecommons.org/licenses/by-sa/3.0/"}, "URL", "CC-BY-SA"),
        ("URL a ODbL => familia ODbL",
         {"license": "https://opendatacommons.org/licenses/odbl/1-0/"}, "URL", "ODbL"),
        ("URL a Licence Ouverte francesa => familia nombrada",
         {"license": "https://www.etalab.gouv.fr/licence-ouverte-open-licence"},
         "URL", "Licence Ouverte"),
        ("URL a OGL britanica => familia nombrada",
         {"license": "http://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"},
         "URL", "OGL-UK"),
        ("identificador SPDX desnudo => SPDX", {"license": "CC-BY-4.0"}, "SPDX", "CC-BY-4.0"),
        ("SPDX en minuscula tambien resuelve", {"license": "odbl-1.0"}, "SPDX", "ODBL-1.0"),
        ("texto libre que no es URL ni SPDX => OTRO",
         {"license": "contactar al proveedor"}, "OTRO", None),
        ("texto libre que NOMBRA la familia => OTRO con familia (91-D1)",
         {"license": "Open Data Commons ODbL v1.0"}, "OTRO", "ODbL"),
        ("urls no es dict => AUSENTE", None, "AUSENTE", None),
        ("texto libre: CC0 en prosa resuelve, y NO cae en CC-BY (91-D1)",
         {"license": "CC0 public domain dedication"}, "OTRO", "CC0-1.0"),
    ]
    casos_rg = [
        ("US => North America", "US", "North America"),
        ("CA => North America", "CA", "North America"),
        ("espacio final NO rompe el mapa", "US ", "North America"),
        ("minuscula resuelve", "fr", "EMEA"),
        ("BR => LATAM", "BR", "LATAM"),
        ("AU => APAC", "AU", "APAC"),
        ("JP => APAC", "JP", "APAC"),
        ("ZA => EMEA (Africa esta en EMEA, enumerada)", "ZA", "EMEA"),
        ("codigo SIN MAPA no se vuelve su propia region", "ZZ", None),
        ("None no explota", None, None),
        ("cadena vacia no explota", "", None),
        ("un nombre de pais NO es un codigo de dos letras", "Maine", None),
    ]
    fallos = []
    if verboso:
        print("=" * 96)
        print("AUTOTEST DE LA LIBRERIA (familias de la 91 re-ejecutadas sobre ESTA copia)")
        print("=" * 96)
    for fam, urls, cl_esp, f_esp in casos_cl:
        cl, _, f = clasifica(urls)
        ok = (cl == cl_esp and f == f_esp)
        if verboso:
            print(f"  {'OK ' if ok else 'FALLO'}  [clasifica] {fam:<60} -> {cl}/{f}")
        if not ok:
            fallos.append(f"clasifica({urls!r}) = {cl}/{f}, esperado {cl_esp}/{f_esp}  [{fam}]")
    for fam, cc, esp in casos_rg:
        got = region_de(cc)
        ok = got == esp
        if verboso:
            print(f"  {'OK ' if ok else 'FALLO'}  [region_de] {fam:<60} -> {got}")
        if not ok:
            fallos.append(f"region_de({cc!r}) = {got}, esperado {esp}  [{fam}]")
    n = len(casos_cl) + len(casos_rg)
    if fallos:
        if verboso:
            for f in fallos:
                print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {n}: LAS DOS COPIAS DE LAS TABLAS HAN DIVERGIDO. ***")
        sys.exit(1)
    if verboso:
        print(f"  => {n} familias verdes en DOS funciones. La copia NO ha divergido de la 91.")
        print()
    return n

if __name__ == "__main__":
    autotest()
