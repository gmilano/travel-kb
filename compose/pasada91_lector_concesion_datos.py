#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de la TERCERA CONCESION -- pasada 91 (travel).

Mide `91-P1`, `91-P2` y `91-P3` sobre el candidato (a) que la pasada 90 nombro:
`MobilityData/mobility-database-catalogs`, el unico sitio donde la pregunta
"que licencia llevan los DATOS de un Punto de Acceso Nacional" se contesta A
ESCALA sin tocar 30 portales.

ENTRADA: el directorio del catalogo clonado, por ARGUMENTO (nunca import desde
dentro: el clon es dato no confiable). Se corre con `python3 -I`.

QUE CLASIFICA, Y POR QUE ESTAS CLASES Y NO OTRAS:
  AUSENTE : el objeto `urls` no trae la clave `license`.  <- NO es lo mismo que
            vacio: el emisor no dijo nada, no dijo "nada".
  VACIO   : la clave existe y su valor es cadena vacia.  (obligacion 82: VACIO
            es estado propio, distinto de AUSENTE y distinto de MUERTO.)
  URL     : el valor es un URL. => NO ES UNA CONCESION: es un PUNTERO A
            TERMINOS. Para saber que permite hay que abrir una pagina por
            proveedor, que es precisamente el coste que esta pasada mide.
  SPDX    : el valor resuelve a un identificador SPDX reconocible.
  OTRO    : hay valor y no es ninguna de las anteriores.

Y para los URL, una SEGUNDA resolucion (obligacion 99: la familia se resuelve
por TITULO *Y* por CUERPO; aqui el "cuerpo" disponible sin red es el HOST y la
RUTA del propio URL):
  el URL apunta a un texto de licencia NOMBRADO (creativecommons.org,
  opendatacommons.org, gnu.org, apache.org, data.gouv.fr/licence-ouverte...)
  => familia NOMBRADA, aunque el campo no sea SPDX.
  el URL apunta al dominio del PROVEEDOR => TERMINOS PROPIETARIOS DEL EMISOR:
  hay que leerlos uno a uno y no hay garantia de que permitan uso comercial.

OBLIGACIONES IMPLEMENTADAS EN CODIGO (no solo en este comentario):
Obligacion  6 / 70 / 83 : autotest DENTRO, una familia por rama, salida 1, y va
  en LAS FUNCIONES QUE SOSTIENEN LAS CONCLUSIONES (`clasifica` y `region_de`).
Obligacion 59 : NO se sella un orden regional sobre un plano SIN ATRIBUCION
  REGIONAL. Aqui la atribucion la trae LA FUENTE (`location.country_code`), no
  la infiero yo. Todo codigo NO mapeado se IMPRIME y NO se mete en ningun
  cubo -- un codigo sin mapa no puede volverse su propia region (la leccion de
  vocabulario cerrado de `retail`).
Obligacion 82 : "no existe" se escribe NO EXISTE O ES PRIVADO.
Obligacion 98 : una ausencia se publica CON SU CONTEO, tambien en el resumen.
"""
import json, os, re, sys, collections

RAIZ = sys.argv[1] if len(sys.argv) > 1 else None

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
def autotest():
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
        ("identificador SPDX desnudo => SPDX",
         {"license": "CC-BY-4.0"}, "SPDX", "CC-BY-4.0"),
        ("SPDX en minuscula tambien resuelve", {"license": "odbl-1.0"}, "SPDX", "ODBL-1.0"),
        ("texto libre que no es URL ni SPDX => OTRO",
         {"license": "contactar al proveedor"}, "OTRO", None),
        ("texto libre que NOMBRA la familia => OTRO con familia",
         {"license": "Open Data Commons ODbL v1.0"}, "OTRO", "ODbL"),
        ("urls no es dict => AUSENTE", None, "AUSENTE", None),
        # --- 91-D1: las familias que el autotest ANADIO al cazar el defecto ---
        ("texto libre: ODbL en prosa resuelve por NOMBRE",
         {"license": "Open Data Commons ODbL v1.0"}, "OTRO", "ODbL"),
        ("texto libre: CC0 en prosa resuelve, y NO cae en CC-BY",
         {"license": "CC0 public domain dedication"}, "OTRO", "CC0-1.0"),
        ("texto libre: CC-BY-SA en prosa no cae en CC-BY",
         {"license": "CC BY-SA 4.0"}, "OTRO", "CC-BY-SA"),
        ("texto libre: no-comercial se detecta (y NO es permisivo)",
         {"license": "Creative Commons Non-Commercial"}, "OTRO", "CC-BY-NC"),
        ("texto libre: Licence Ouverte en prosa",
         {"license": "Licence Ouverte / Open Licence"}, "OTRO", "Licence Ouverte"),
        ("texto libre SIN familia sigue devolviendo None (rama NEGATIVA)",
         {"license": "contactar al proveedor"}, "OTRO", None),
        ("URL con el nombre en la RUTA y host desconocido resuelve",
         {"license": "https://datos.ejemplo.gob/terminos/odbl-1-0.html"}, "URL", "ODbL"),
    ]
    casos_reg = [
        ("US => North America", "US", "North America"),
        ("`US ` con espacio sobrante NO crea cubo nuevo", "US ", "North America"),
        ("minuscula se normaliza", "us", "North America"),
        ("CA => North America", "CA", "North America"),
        ("MX => LATAM, no North America", "MX", "LATAM"),
        ("BR => LATAM", "BR", "LATAM"),
        ("ES => EMEA", "ES", "EMEA"),
        ("EG => EMEA (Africa entra en EMEA)", "EG", "EMEA"),
        ("AE => EMEA (Oriente Medio entra en EMEA)", "AE", "EMEA"),
        ("JP => APAC", "JP", "APAC"),
        ("AU => APAC", "AU", "APAC"),
        ("IN => APAC", "IN", "APAC"),
        ("codigo sin mapa devuelve None, NO una region", "ZZ", None),
        ("cadena vacia devuelve None", "", None),
        ("None devuelve None", None, None),
        ("codigo de 3 letras NO es ISO-2 => None", "USA", None),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST DE LAS DOS FUNCIONES QUE SOSTIENEN LAS CONCLUSIONES")
    print("=" * 100)
    print("  [clasifica] -- de ella dependen `91-P1` y `91-P2`")
    for fam, urls, esp_c, esp_f in casos_cl:
        c, _, f = clasifica(urls)
        ok = (c == esp_c and f == esp_f)
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<58} -> {c}/{f}")
        if not ok:
            fallos.append(f"clasifica({urls!r}) = {c}/{f}, esperado {esp_c}/{esp_f}  [{fam}]")
    print("  [region_de] -- de ella depende `91-P3`, y la obligacion 59")
    for fam, cc, esp in casos_reg:
        got = region_de(cc)
        ok = got == esp
        print(f"    {'OK ' if ok else 'FALLO'}  {fam:<58} -> {got}")
        if not ok:
            fallos.append(f"region_de({cc!r}) = {got}, esperado {esp}  [{fam}]")
    n = len(casos_cl) + len(casos_reg)
    if fallos:
        print()
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {n}: el lector NO esta verificado. ***")
        sys.exit(1)
    print(f"  => {n} familias verdes en DOS funciones. El instrumento esta ESTRENADO.")
    print()

autotest()
if not RAIZ:
    print("sin directorio de catalogo: solo autotest. Uso: pasada91_lector_concesion_datos.py <dir>")
    sys.exit(0)

# --- lectura ---------------------------------------------------------------
ficheros = []
for base, _, nombres in os.walk(os.path.join(RAIZ, "catalogs")):
    for nm in nombres:
        if nm.endswith(".json"):
            ficheros.append(os.path.join(base, nm))
ficheros.sort()

filas = []
rotos = []
for fp in ficheros:
    try:
        with open(fp, encoding="utf-8") as fh:
            d = json.load(fh)
    except Exception as e:
        rotos.append((fp, str(e)[:60]))
        continue
    loc = d.get("location") or {}
    cc = loc.get("country_code")
    clase, val, fam = clasifica(d.get("urls"))
    filas.append({
        "f": os.path.relpath(fp, RAIZ), "tipo": d.get("data_type"),
        "prov": d.get("provider"), "cc": cc, "reg": region_de(cc),
        "clase": clase, "val": val, "fam": fam,
        "oficial": str(d.get("is_official")),
    })

N = len(filas)
print("=" * 100)
print(f"CATALOGO LEIDO: {N:,} filas de feed en {len(ficheros):,} ficheros JSON"
      f"   (ilegibles: {len(rotos)})")
print("=" * 100)
for fp, e in rotos[:5]:
    print(f"  ILEGIBLE: {fp} -- {e}")

# --- 91-P1(a): la clase del campo ------------------------------------------
print()
print("=" * 100)
print("`91-P1(a)` -- LA CLASE DEL CAMPO DE LICENCIA POR FILA.  Cota sellada: VACIO+AUSENTE+URL > 50 %")
print("=" * 100)
cl = collections.Counter(r["clase"] for r in filas)
for c, n in cl.most_common():
    print(f"  {c:<10} {n:>6}   {100.0*n/N:>6.2f} %")
no_spdx = cl["AUSENTE"] + cl["VACIO"] + cl["URL"]
print(f"  {'-'*40}")
print(f"  AUSENTE+VACIO+URL = {no_spdx:,} de {N:,} = {100.0*no_spdx/N:.2f} %")
print(f"  SPDX              = {cl['SPDX']:,} = {100.0*cl['SPDX']/N:.2f} %")
print(f"  => `91-P1(a)` {'SE CUMPLE' if no_spdx > N/2 else 'NO SE CUMPLE'}"
      f"  (cota: > 50 %)")
print(f"  => cláusula 4 (el campo EXISTE en el catálogo): "
      f"{'SI, existe' if cl['AUSENTE'] < N else 'NO EXISTE'}"
      f"  -- la clave aparece en {N - cl['AUSENTE']:,} filas")

# --- 91-P1(b): entre las resolubles, que familia -----------------------------
print()
print("=" * 100)
print("`91-P1(b)` -- ENTRE LAS FILAS CON FAMILIA RESOLUBLE, ¿DOMINA UNA PERMISIVA DE SOFTWARE?")
print("=" * 100)
res = [r for r in filas if r["fam"]]
fams = collections.Counter(r["fam"] for r in res)
print(f"  filas con familia resoluble: {len(res):,} de {N:,} ({100.0*len(res)/N:.2f} %)")
for f, n in fams.most_common(20):
    print(f"    {f:<22} {n:>5}   {100.0*n/max(1,len(res)):>6.2f} % de las resolubles")
SOFT = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "GPL-familia"}
n_soft = sum(n for f, n in fams.items() if f in SOFT)
print(f"  {'-'*40}")
print(f"  familias PERMISIVAS DE SOFTWARE (MIT/Apache/BSD): {n_soft} = "
      f"{100.0*n_soft/max(1,len(res)):.2f} % de las resolubles")
print(f"  => `91-P1(b)` {'SE CUMPLE' if n_soft <= len(res)/2 else 'NO SE CUMPLE'}"
      f"  (ninguna permisiva de software alcanza la mayoría)")

# --- el coste real: URL sin familia = terminos del proveedor -----------------
print()
print("=" * 100)
print("EL COSTE DE DILIGENCIA, QUE ES LO QUE ESTA PASADA EXISTE PARA CIFRAR")
print("=" * 100)
url_sin = [r for r in filas if r["clase"] == "URL" and not r["fam"]]
hosts = collections.Counter(
    re.sub(r"^https?://", "", r["val"]).split("/")[0].lower() for r in url_sin)
print(f"  filas cuyo campo es un URL a términos del PROVEEDOR (sin familia nombrada):"
      f" {len(url_sin):,} = {100.0*len(url_sin)/N:.2f} %")
print(f"  dominios DISTINTOS que habría que leer uno a uno: {len(hosts):,}")
print(f"  los 12 más frecuentes:")
for h, n in hosts.most_common(12):
    print(f"    {h:<44} {n:>4} feeds")

# --- 91-P3: orden regional ---------------------------------------------------
print()
print("=" * 100)
print("`91-P3` -- ORDEN REGIONAL.  Atribución de LA FUENTE (`location.country_code`), no inferida")
print("=" * 100)
sin_mapa = collections.Counter(r["cc"] for r in filas if r["reg"] is None)
print(f"  OBLIGACION 59: códigos SIN MAPA, impresos y NO metidos en ningún cubo: "
      f"{sum(sin_mapa.values())} filas, {len(sin_mapa)} códigos distintos")
for cc, n in sin_mapa.most_common(12):
    print(f"    {str(cc)!r:<16} {n:>4} filas   <== NO cuenta en ninguna región")
print()
print(f"  {'región':<16}{'filas':>7}{'nombrada':>10}{'%':>9}{'URL-prov':>10}{'ausente':>9}{'vacío':>8}")
print("  " + "-" * 76)
porc = {}
for reg in ["North America", "EMEA", "APAC", "LATAM"]:
    sub = [r for r in filas if r["reg"] == reg]
    if not sub:
        print(f"  {reg:<16}{0:>7}   HUECO -- sin filas; el orden NO se establece aquí")
        porc[reg] = None
        continue
    nom = sum(1 for r in sub if r["fam"])
    up  = sum(1 for r in sub if r["clase"] == "URL" and not r["fam"])
    au  = sum(1 for r in sub if r["clase"] == "AUSENTE")
    va  = sum(1 for r in sub if r["clase"] == "VACIO")
    p = 100.0 * nom / len(sub)
    porc[reg] = p
    print(f"  {reg:<16}{len(sub):>7}{nom:>10}{p:>8.2f}%{up:>10}{au:>9}{va:>8}")
vivos = {k: v for k, v in porc.items() if v is not None}
if len(vivos) == 4:
    media = sum(vivos.values()) / 4
    mayor = max(vivos, key=vivos.get)
    menor = min(vivos, key=vivos.get)
    print("  " + "-" * 76)
    print(f"  media de las cuatro: {media:.2f} %   mayor: {mayor} ({vivos[mayor]:.2f} %)"
          f"   menor: {menor} ({vivos[menor]:.2f} %)")
    c1 = mayor == "EMEA" and vivos["EMEA"] > media
    c2 = menor == "LATAM" and vivos["LATAM"] < media
    print(f"  => cláusula 1 (EMEA la mayor y por encima de la media): {'SI' if c1 else 'NO'}")
    print(f"  => cláusula 2 (LATAM la menor y por debajo de la media): {'SI' if c2 else 'NO'}")
    print(f"  => `91-P3` {'SE CUMPLE' if (c1 and c2) else 'NO SE CUMPLE'}")
else:
    print("  => `91-P3` INPUNTUABLE o con HUECO: no las cuatro regiones tienen filas")

# --- desglose por region de las familias nombradas ---------------------------
print()
print("=" * 100)
print("QUÉ FAMILIA CONCRETA APARECE EN CADA REGIÓN (lo que se puede firmar en una propuesta)")
print("=" * 100)
for reg in ["North America", "EMEA", "APAC", "LATAM"]:
    sub = [r for r in filas if r["reg"] == reg and r["fam"]]
    cnt = collections.Counter(r["fam"] for r in sub)
    print(f"  {reg}: {len(sub)} filas con familia -> "
          + (", ".join(f"{f} ({n})" for f, n in cnt.most_common(8)) or "NINGUNA"))

# --- oficialidad: el feed del EMISOR frente al de un tercero -----------------
print()
print("=" * 100)
print("¿CAMBIA ALGO QUE EL FEED SEA OFICIAL DEL EMISOR? (el cruce que nadie ha hecho)")
print("=" * 100)
for of in ["True", "False", "None"]:
    sub = [r for r in filas if r["oficial"] == of]
    if not sub: continue
    nom = sum(1 for r in sub if r["fam"])
    print(f"  is_official={of:<6} {len(sub):>6} filas, {nom:>4} con familia nombrada "
          f"({100.0*nom/len(sub):.2f} %)")
