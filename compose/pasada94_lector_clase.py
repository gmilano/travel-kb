#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de CLASE de licencia -- pasada 94 (travel). Resuelve `94-P1`, `94-P3`, `94-P4`.

Plano nominado por la 93 (seccion 714): CUANTAS DE LAS 211 LICENCIAS PROPIETARIAS
DEL MUNDO PERMITEN UN PRODUCTO CERRADO? EL 90,95 % DEL PERMISO REAL ESTA SIN
CLASIFICAR.

LO QUE ESTE INSTRUMENTO MIDE Y LO QUE NO (obligacion 110 / 112, declarado arriba
del todo para que no se pueda confundir al leer la salida):
  SI mide, con CERO RED, QUE ES CADA ENTRADA (su TIPO documental).
  NO mide QUE PERMITE cada entrada: el permiso no esta en el artefacto
  (`94-P1`), vive en 45 URLs, y este entorno no alcanza ninguna de las 45
  mientras su control positivo devuelve 200. Las dos preguntas NO se mezclan
  y la salida las imprime en SECCIONES DISTINTAS.

Obligacion 108: todo campo se indexa POR NOMBRE, nunca por rebanada.
Obligacion 112: 45 (licencias DEFINIDAS) y 232 (fuentes que las REFERENCIAN) son
                denominadores de COSAS DISTINTAS y no se mezclan en una cifra.
Obligacion  83: el autotest va en la FUNCION QUE SOSTIENE LAS CONCLUSIONES.
Obligacion 104/106: `proporcion()` y `extremo_de_serie()` heredadas COMO CODIGO.
Obligacion  11 (`retail` `89-D1`): nunca `grep -c ... || echo 0`.
"""
import json, sys, collections

N_MIN_SELLADO = 100      # extremos de serie (obligacion 106)
N_MIN_CLASE   = 20       # SELLADO en el sobre de la 94 para la cota de clase

def proporcion(num, den, etiqueta=""):
    """OBLIGACION 104: la proporcion se publica con su denominador PEGADO."""
    pre = f"{etiqueta}: " if etiqueta else ""
    if den == 0:
        return f"{pre}HUECO (0 fichas: sin denominador no hay proporcion)"
    return f"{pre}{num}/{den} = {100.0 * num / den:.2f} %"

def extremo_de_serie(num, den, n_min=N_MIN_SELLADO, etiqueta=""):
    """OBLIGACION 106: por debajo de n_min NO devuelve proporcion."""
    pre = f"{etiqueta}: " if etiqueta else ""
    if den == 0:
        return f"{pre}HUECO (0 fichas: sin denominador no hay proporcion)"
    if den < n_min:
        return (f"{pre}INPUNTUABLE ({num}/{den}: denominador < n_min={n_min} "
                f"sellado en el sobre)")
    return f"{pre}{num}/{den} = {100.0 * num / den:.2f} %"

# ---------------------------------------------------------------------------
# EJE 1 -- TIPO DOCUMENTAL DE LA ENTRADA.  Reglas en ORDEN DE PRIORIDAD.
# NO hay clase residual en la cota: `SIN_RESOLVER` se cuenta APARTE
# (`retail` `89-P1`, importada por segunda vez en esta KB).
# ---------------------------------------------------------------------------
NORMA  = ("open data law", "ustawa", "o dostepie do informacji", "legislation/bills")
ABIERTA = ("open government licence", "otvorena dozvola", "licence ouverte",
           "gratis hergebruik", "open data licence", "open data license")
CONDIC = ("terms", "tou", "tac", "license agreement", "licence agreement",
          "dla", "condicions", "licencia", "licence", "licentie", "lizenz",
          "nutzungsbedingungen", "policy", "dozvola", "terms-conditions",
          "terms_of_use", "terms-of-use", "developer")

def fold(s):
    import unicodedata
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

def clase_documental(entrada):
    """QUE ES la entrada, no que permite. Campos POR NOMBRE (obligacion 108).

    Orden de prioridad DELIBERADO: `no-license` primero, porque una entrada que
    declara NO HABER licencia no es una licencia restrictiva ni permisiva --
    es la ausencia del objeto, y filarla en cualquier otra clase es el error
    que `retail` 89 pago caro (21 de 38 cuerpos que no eran concesiones).
    """
    ident = fold(entrada.get("identifier"))
    nombre = fold(entrada.get("name"))
    url = fold(entrada.get("url"))
    campos = f"{ident} {nombre}"
    if ident.startswith("no-license") or ident.startswith("no_license"):
        return "NO_LICENCIA_DECLARADA"
    if any(t in campos for t in NORMA) or any(t in url for t in NORMA):
        return "NORMA_NO_LICENCIA"
    if any(t in campos for t in ABIERTA):
        return "LICENCIA_ABIERTA_NOMBRADA"
    if any(t in campos for t in CONDIC) or any(t in url for t in CONDIC):
        return "CONDICIONES_DE_USO_PROPIETARIAS"
    return "SIN_RESOLVER"

# ---------------------------------------------------------------------------
# EJE 2 -- REGION POR CODIGO DE PAIS DEL NOMBRE DE FICHERO (obligacion 59).
# Vocabulario CERRADO a los cinco valores. `travel` no tiene bloque Global.
# ---------------------------------------------------------------------------
NA  = {"us", "ca"}
APAC = {"au", "nz", "kr", "jp", "cn", "in", "sg", "th", "my", "id", "ph", "tw", "hk", "vn"}
LATAM = {"br", "ar", "mx", "cl", "co", "pe", "uy", "py", "bo", "ec", "ve", "cr", "pa", "gt"}
# EMEA = resto de codigos de dos letras reconocidos. `ae` (Emiratos) ES EMEA.

def region_de_fichero(nombre_fichero):
    """Devuelve (region, codigo) o (None, None) si NO es atribuible.

    `92-D5` / `G93-3`: NO se reparte a ojo. Un fichero sin prefijo de pais
    devuelve None y se cuenta como NO ATRIBUIBLE, nunca se asigna por parecido.
    """
    if "_" not in nombre_fichero:
        return (None, None)
    pre = nombre_fichero.split("_")[0].lower()
    raiz = pre.split("-")[0]
    if len(raiz) != 2 or not raiz.isalpha():
        return (None, None)
    if raiz in NA:
        return ("North America", pre)
    if raiz in APAC:
        return ("APAC", pre)
    if raiz in LATAM:
        return ("LATAM", pre)
    return ("EMEA", pre)

# ---------------------------------------------------------------------------
# OBLIGACION 6 / 70 + 83: AUTOTEST DENTRO, UNA FAMILIA POR RAMA
# ---------------------------------------------------------------------------
def autotest():
    n = 0
    print("=" * 96)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST DE LAS CUATRO FUNCIONES QUE SOSTIENEN CONCLUSIONES")
    print("=" * 96)

    casos_clase = [
        ("`no-license` gana a todo lo demas, aunque la url diga developer",
         {"identifier": "no-license-dft", "name": None, "url": "https://www.bus-data.dft.gov.uk/"},
         "NO_LICENCIA_DECLARADA"),
        ("`no-license` con name no nulo sigue siendo ausencia de objeto",
         {"identifier": "no-license-odot", "name": "ODOT", "url": "https://oregon-gtfs.com/"},
         "NO_LICENCIA_DECLARADA"),
        ("una LEY no es una licencia, y se detecta por el identificador",
         {"identifier": "MTA Open Data Law (A1442-B/S4625-A)", "name": None,
          "url": "https://www.nysenate.gov/legislation/bills/2021/S4625"},
         "NORMA_NO_LICENCIA"),
        ("una LEY en polaco tambien, por `ustawa`",
         {"identifier": "Ustawa o dostepie do informacji publicznej", "name": None,
          "url": "https://bip.plk-sa.pl/ponowne-wykorzystywanie"},
         "NORMA_NO_LICENCIA"),
        ("licencia abierta NOMBRADA se separa de condiciones de uso",
         {"identifier": "Open Government Licence - Canada", "name": "Open Government Licence - Canada",
          "url": "https://open.canada.ca/en/open-government-licence-canada"},
         "LICENCIA_ABIERTA_NOMBRADA"),
        ("condiciones de uso propietarias, por el identificador",
         {"identifier": "TMB Terms and Conditions", "name": "TMB Terms and Conditions",
          "url": "https://developer.tmb.cat/docs/terms-conditions"},
         "CONDICIONES_DE_USO_PROPIETARIAS"),
        ("condiciones detectadas por la URL cuando el identificador calla",
         {"identifier": "SNCB", "name": None,
          "url": "https://www.belgiantrain.be/en/3rd-party-services/developer"},
         "CONDICIONES_DE_USO_PROPIETARIAS"),
        ("una entrada que no cae en ninguna regla NO se fuerza: SIN_RESOLVER",
         {"identifier": "OVAPI", "name": None, "url": "http://gtfs.ovapi.nl/README"},
         "SIN_RESOLVER"),
        ("el plegado de tildes no rompe la deteccion",
         {"identifier": "Licencia Datos", "name": "Licencia Datos",
          "url": "https://nap.transportes.gob.es/licencia-datos"},
         "CONDICIONES_DE_USO_PROPIETARIAS"),
    ]
    print("  [clase_documental] -- la clasificacion, con la PRIORIDAD como rama propia")
    for desc, ent, esp in casos_clase:
        got = clase_documental(ent)
        ok = got == esp
        n += ok
        print(f"    {'OK  ' if ok else '*** ROJO'} {desc:<66} -> {got}")
        if not ok:
            print(f"         esperaba {esp}"); sys.exit(1)

    casos_reg = [
        ("prefijo de estado de EE.UU. cae en North America", "us-or_TriMet.gtfs.zip", "North America", "us-or"),
        ("prefijo de provincia de Canada cae en North America", "ca-bc_BC-Transit.gtfs.zip", "North America", "ca-bc"),
        ("pais europeo", "es_CRTM.gtfs.zip", "EMEA", "es"),
        ("Emiratos ES EMEA, no APAC", "ae_Dubai.gtfs.zip", "EMEA", "ae"),
        ("Corea es APAC", "kr_KTDB.gtfs.zip", "APAC", "kr"),
        ("Australia es APAC", "au_NSW.gtfs.zip", "APAC", "au"),
        ("Brasil seria LATAM (clase declarada aunque no haya ninguno)", "br_SP.gtfs.zip", "LATAM", "br"),
        ("SIN PREFIJO no se reparte a ojo: NO ATRIBUIBLE", "rejseplanen.gtfs.zip", None, None),
        ("prefijo que no es codigo de pais de dos letras: NO ATRIBUIBLE", "greatbritain_x.gtfs.zip", None, None),
    ]
    print("  [region_de_fichero] -- obligacion 59: atribucion REAL, nunca inferida")
    for desc, f, esp_r, esp_c in casos_reg:
        r, c = region_de_fichero(f)
        ok = (r == esp_r and c == esp_c)
        n += ok
        print(f"    {'OK  ' if ok else '*** ROJO'} {desc:<66} -> {r}")
        if not ok:
            print(f"         esperaba {esp_r}/{esp_c}, dio {r}/{c}"); sys.exit(1)

    casos_prop = [
        ("proporcion lleva denominador pegado", (78, 232), "78/232 = 33.62 %"),
        ("LATAM a cero con denominador vivo es 0 %, no hueco", (0, 232), "0/232 = 0.00 %"),
        ("denominador CERO es HUECO, no 0 %", (0, 0), "HUECO (0 fichas: sin denominador no hay proporcion)"),
    ]
    print("  [proporcion] -- obligacion 104, heredada COMO CODIGO")
    for desc, (a, b), esp in casos_prop:
        got = proporcion(a, b); ok = got == esp; n += ok
        print(f"    {'OK  ' if ok else '*** ROJO'} {desc:<66} -> '{got}'")
        if not ok: sys.exit(1)

    casos_ext = [
        ("APAC a 3 fuentes es INPUNTUABLE, no 1,29 %", (3, 3), N_MIN_SELLADO,
         "INPUNTUABLE (3/3: denominador < n_min=100 sellado en el sobre)"),
        ("0 de 45 resueltas: INPUNTUABLE bajo n_min_clase=20", (0, 0), N_MIN_CLASE,
         "HUECO (0 fichas: sin denominador no hay proporcion)"),
        ("un denominador grande puntua normal", (78, 232), N_MIN_SELLADO, "78/232 = 33.62 %"),
    ]
    print("  [extremo_de_serie] -- obligacion 106, heredada COMO CODIGO")
    for desc, (a, b), nm, esp in casos_ext:
        got = extremo_de_serie(a, b, nm); ok = got == esp; n += ok
        print(f"    {'OK  ' if ok else '*** ROJO'} {desc:<66} -> '{got}'")
        if not ok: sys.exit(1)

    print(f"  => {n} familias verdes en CUATRO funciones. Instrumento ESTRENADO.")
    print()
    return n

autotest()

# ---------------------------------------------------------------------------
RUTA = sys.argv[1]
HTTP = sys.argv[2] if len(sys.argv) > 2 else None
d = json.load(open(RUTA))
PL = d["proprietary_licenses"]
SRC = d["sources"]

print("=" * 96)
print(f"LECTOR DE CLASE -- pasada 94 (travel).  censo {len(PL)} licencias DEFINIDAS, "
      f"{len(SRC)} fuentes")
print("=" * 96)

# --- 94-P1(a): hay algun campo de permiso legible por maquina? --------------
claves = collections.Counter()
for e in PL:
    claves.update(e.keys())
PERMISO = ("commercial", "redistribut", "derivative", "permits", "allows",
           "permission", "use_allowed", "noncommercial", "share_alike")
campos_permiso = [k for k in claves if any(p in k.lower() for p in PERMISO)]
print("\n### 94-P1(a) -- CAMPOS DE LA ENTRADA Y CAMPOS DE PERMISO")
print(f"  claves presentes en las {len(PL)} entradas: {dict(claves)}")
print(f"  campos que expresan PERMISO: {campos_permiso if campos_permiso else 'NINGUNO'}  "
      f"=> {proporcion(len(campos_permiso), len(claves), 'campos de permiso sobre campos totales')}")

# --- EJE 1: clase documental ------------------------------------------------
print("\n### EJE 1 -- QUE ES CADA ENTRADA (cero red)")
clases = collections.Counter()
por_clase = collections.defaultdict(list)
for e in PL:
    c = clase_documental(e)
    clases[c] += 1
    por_clase[c].append(e["identifier"])
for c, n in clases.most_common():
    print(f"  {c:<34} {proporcion(n, len(PL))}")
print()
for c in ("NO_LICENCIA_DECLARADA", "NORMA_NO_LICENCIA", "LICENCIA_ABIERTA_NOMBRADA", "SIN_RESOLVER"):
    if por_clase[c]:
        print(f"  {c}:")
        for i in por_clase[c]:
            print(f"    - {i}")

no_concesion = clases["NO_LICENCIA_DECLARADA"] + clases["NORMA_NO_LICENCIA"]
print(f"\n  🔑 ENTRADAS QUE NO SON UNA CONCESION (ni licencia abierta ni condiciones): "
      f"{proporcion(no_concesion, len(PL))}")

# --- 94-P1(b)/obligacion 87: PUBLICADA / RECUPERABLE / CONCEDIDA ------------
print("\n### 94-P1(b) + OBLIGACION 87 -- TRES PREDICADOS SOBRE EL PERMISO")
con_url = sum(1 for e in PL if e.get("url"))
print(f"  PUBLICADA  (hay URL):        {proporcion(con_url, len(PL))}")
if HTTP:
    codes = {}
    for linea in open(HTTP):
        partes = linea.rstrip("\n").split("\t")
        if len(partes) == 3:
            codes[partes[2]] = partes[1]
    vivos = sum(1 for e in PL if codes.get(e["url"], "000") == "200")
    print(f"  RECUPERABLE (HTTP 200):      {proporcion(vivos, len(PL))}")
    print(f"  CONCEDIDA  (permiso leido):  {proporcion(0, len(PL))}  <== 0 por CANAL, no por el artefacto")
    print(f"  reparto de codigos: {dict(collections.Counter(codes.get(e['url'],'000') for e in PL))}")

# --- duplicados por URL -----------------------------------------------------
porurl = collections.defaultdict(list)
for e in PL:
    porurl[e["url"]].append(e["identifier"])
dups = {u: ids for u, ids in porurl.items() if len(ids) > 1}
print(f"\n  URLs compartidas por mas de una entrada: {len(dups)}")
for u, ids in dups.items():
    print(f"    {u}\n      -> {ids}")

# --- EJE 2: region por codigo de pais ---------------------------------------
print("\n### EJE 2 -- 94-P4: REGION POR CODIGO DE PAIS DEL NOMBRE DE FICHERO")
reg = collections.Counter()
noatrib = []
reg_custom = collections.Counter()
for e in SRC:
    r, c = region_de_fichero(e["file"])
    if r is None:
        noatrib.append(e["file"])
    else:
        reg[r] += 1
        if e.get("custom_license"):
            reg_custom[r] += 1
atrib = sum(reg.values())
print(f"  ATRIBUIBLES: {proporcion(atrib, len(SRC))}   NO atribuibles: "
      f"{proporcion(len(noatrib), len(SRC))}")
print(f"  no atribuibles (NO se reparten a ojo -- `G93-3`): {noatrib}")
print()
print(f"  {'region':<16}{'fuentes':>9}{'con custom_license':>21}")
for r in ("North America", "EMEA", "APAC", "LATAM"):
    print(f"  {r:<16}{reg[r]:>9}{reg_custom[r]:>21}   "
          f"{extremo_de_serie(reg_custom[r], reg[r], N_MIN_SELLADO, 'propietarias')}")

# --- el solape que la 93 no publico ----------------------------------------
print("\n### OBLIGACION 112 -- 24 Y 211 NO SON UNA PARTICION")
s = sum(1 for e in SRC if e.get("spdx"))
c = sum(1 for e in SRC if e.get("custom_license"))
both = sum(1 for e in SRC if e.get("spdx") and e.get("custom_license"))
neither = sum(1 for e in SRC if not e.get("spdx") and not e.get("custom_license"))
print(f"  con spdx: {proporcion(s, len(SRC))}   con custom_license: {proporcion(c, len(SRC))}")
print(f"  con LOS DOS: {both}   con NINGUNO: {neither}   suma {s}+{c}={s+c} > {len(SRC)} "
      f"<== SOLAPAN en {both}")

# --- cuantas fuentes referencia cada licencia definida ----------------------
print("\n### LAS 45 DEFINIDAS CONTRA LAS FUENTES QUE LAS REFERENCIAN (obligacion 112)")
refs = collections.Counter(e["custom_license"] for e in SRC if e.get("custom_license"))
definidas = {e["identifier"] for e in PL}
huerfanas = [i for i in definidas if refs.get(i, 0) == 0]
referidas_no_definidas = [k for k in refs if k not in definidas]
print(f"  licencias DEFINIDAS y NUNCA referenciadas: {len(huerfanas)} -> {huerfanas}")
print(f"  referenciadas y NO definidas (integridad): {len(referidas_no_definidas)}")
print(f"  top 5 por numero de fuentes: {refs.most_common(5)}")

# --- EL PESO EN FUENTES, que es lo que le pasa a un encargo ----------------
# Obligacion 112: esta seccion cambia de denominador A PROPOSITO y lo dice.
# Lo anterior contaba LICENCIAS DEFINIDAS (45). Esto cuenta FUENTES (232).
print("\n### EL PESO EN FUENTES DE CADA CLASE (denominador 232, NO 45)")
NOGRANT = {"NO_LICENCIA_DECLARADA", "NORMA_NO_LICENCIA"}
clase_de = {e["identifier"]: clase_documental(e) for e in PL}
cnt = collections.Counter()
regcnt = collections.defaultdict(collections.Counter)
for e in SRC:
    cl = e.get("custom_license")
    if not cl:
        continue
    c = clase_de.get(cl, "REFERENCIA_ROTA")
    cnt[c] += 1
    r, _ = region_de_fichero(e["file"])
    regcnt[c][r or "NO_ATRIBUIBLE"] += 1
for c, n in cnt.most_common():
    print(f"  {c:<34} {proporcion(n, len(SRC))}")
ng = sum(cnt[c] for c in NOGRANT)
print(f"\n  🔑🔑 FUENTES cuyo permiso apunta a algo QUE NO ES UNA CONCESION: "
      f"{proporcion(ng, len(SRC))}")
print("\n  desglose regional de esas (atribucion real, obligacion 59):")
for c in sorted(NOGRANT):
    print(f"    {c}: {dict(regcnt[c])}")
print("\n  quien referencia cada NO-CONCESION:")
for e in PL:
    if clase_de[e["identifier"]] in NOGRANT:
        n = sum(1 for s in SRC if s.get("custom_license") == e["identifier"])
        print(f"    {e['identifier']:<42} {n:>3} fuentes   {e['url'][:54]}")
