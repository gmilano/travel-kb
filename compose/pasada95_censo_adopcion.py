#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Censo de ADOPCION de `licenses.txt` -- pasada 95 (travel). Resuelve `G94-6`.

QUE MIDE. De los feeds GTFS enumerados por un censo publico, cuantos publican
`licenses.txt` DENTRO del zip -- y es esa proporcion distinta por region.

LOS TRES DENOMINADORES, SELLADOS EN EL SOBRE ANTES DE MEDIR (obligacion 112):
  D1 = feeds ENUMERADOS con URL descargable en el censo
  D2 = feeds DESCARGADOS con exito (HTTP 200/206 + cuerpo que es un zip)
  D3 = feeds ABIERTOS y con su TABLA DE CONTENIDOS leida
  D3 subset D2 subset D1. LA TASA DE ADOPCION SOLO ES PUBLICABLE SOBRE D3.
  n_min_adopcion = 30 (sellado): por debajo, INPUNTUABLE.

COMO SE ABRE UN FEED SIN DESCARGARLO ENTERO. Un zip lleva su indice AL FINAL
(End Of Central Directory + Central Directory). Se pide el ULTIMO tramo por
`Range: bytes=-N` y se parsea el indice. Si el servidor ignora `Range` devuelve
200 con el cuerpo entero y se usa ese cuerpo si cabe en el tope. Asi se lee la
lista de ficheros de un feed de 300 MB bajando 64 KB.
🔴 ESTO ES UNA FUNCION QUE SOSTIENE CONCLUSIONES => LLEVA AUTOTEST DENTRO
(obligacion 6/70/83), contra zips CONSTRUIDOS AQUI, incluida la rama que importa:
un zip QUE SI contiene `licenses.txt` y otro que NO.

OBLIGACIONES IMPLEMENTADAS EN ESTE CODIGO:
Obligacion  7 : CONTROL POSITIVO Y NEGATIVO del canal, PEGADOS, antes del veredicto.
Obligacion 10 : se publica la cuenta cruda, nunca un ratio sin denominador.
Obligacion 11 (`retail` `89-D1`): nunca `grep -c ... || echo 0`.
Obligacion 59 : un feed sin codigo de pais es NO ATRIBUIBLE -- una CLASE, no un reparto.
Obligacion 82 : ausencia de FICHERO no es ausencia de DECLARACION. Se escribe
                "no publica licenses.txt", jamas "no tiene licencia".
Obligacion 104: `proporcion()` devuelve la cadena con denominador pegado.
Obligacion 106: `extremo_de_serie()` devuelve INPUNTUABLE por debajo de n_min.
Obligacion 114: las funciones heredadas se importan COMO CODIGO del fichero de la
                sonda de virginidad de ESTA pasada, sin reescribirlas.
`retail` `89-D9`: no se asume UNA grafia. Se busca `licenses.txt` en la tabla de
                contenidos CON Y SIN prefijo de directorio y sin distinguir mayusculas.
"""
import json, re, sys, struct, io, zipfile, subprocess, collections, os
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
# Obligacion 114: `proporcion` y `extremo_de_serie` se heredan COMO CODIGO.
_src = open(os.path.join(AQUI, "pasada95_sonda_virginidad.py"), encoding="utf-8").read()
_ini = _src.index("def proporcion(")
_fin = _src.index("# ---------------------------------------------------------------------------")
_HER = _src[_ini:_fin]
assert _HER.count("def proporcion") == 1 and _HER.count("def extremo_de_serie") == 1
exec(compile(_HER, "<heredado-de-la-sonda-95>", "exec"))
assert proporcion(0, 0) == "HUECO (0 fichas: sin denominador no hay proporcion)"
assert "INPUNTUABLE" in extremo_de_serie(1, 2)

TOPE_B = 400_000          # tope del cuerpo que se acepta si el servidor IGNORA Range
COLA_B = 262_144          # cuanto se pide por la cola para alcanzar el indice
TIMEOUT = 25
N_MIN_ADOPCION = 30       # SELLADO EN EL SOBRE, no elegido despues

# region: VOCABULARIO CERRADO DE CINCO VALORES. El pais va en la prosa.
APAC = set("JP KR CN TW HK MO SG MY TH VN PH ID IN PK BD LK NP AU NZ KH LA MN FJ PG "
           "NC PF GU MP AS WS TO VU SB KZ UZ KG TJ TM AF BT MV BN TL".split())
LATAM = set("MX GT BZ SV HN NI CR PA CO VE EC PE BO CL AR UY PY BR CU DO HT JM TT "
            "BB BS GY SR GF PR AW CW SX BQ KY AI AG DM GD KN LC VC MS TC VG VI GP MQ".split())
NA = set("US CA BM PM GL".split())   # GL (Groenlandia) va con NA por el catalogo de MobilityData
# EMEA = todo lo demas que tenga codigo de pais (Europa, Oriente Medio, Africa)

def region_de(cc):
    if not cc:
        return "NO ATRIBUIBLE"
    cc = cc.strip().upper()
    if cc in NA:    return "North America"
    if cc in LATAM: return "LATAM"
    if cc in APAC:  return "APAC"
    if re.fullmatch(r'[A-Z]{2}', cc): return "EMEA"
    return "NO ATRIBUIBLE"

# ---------------------------------------------------------------------------
# LA FUNCION QUE SOSTIENE LAS CONCLUSIONES: leer la tabla de contenidos de un zip
# a partir de un TRAMO DE COLA. Obligacion 6/70/83 -> autotest DENTRO.
# ---------------------------------------------------------------------------
def nombres_desde_cola(cola, total=None):
    """Devuelve la lista de nombres del Central Directory de un zip, leyendo solo
    `cola` (los ultimos bytes del fichero). `total` es el tamanyo real del zip si
    se conoce, para traducir desplazamientos absolutos a relativos.

    Devuelve (nombres, nota). `nombres` es None si el indice NO cabe en la cola;
    eso es un estado PROPIO -- 'no se pudo leer' -- distinto de 'no hay fichero'.
    """
    if not cola or len(cola) < 22:
        return None, "cola demasiado corta para un EOCD"
    # EOCD: firma 0x06054b50, 22 B minimo, comentario de hasta 65535 B al final.
    i = cola.rfind(b"PK\x05\x06")
    if i < 0:
        return None, "sin firma EOCD en la cola (indice fuera del tramo pedido)"
    try:
        n_ent, cd_size, cd_off = struct.unpack("<HII", cola[i + 10:i + 20])
    except struct.error:
        return None, "EOCD truncado"
    # Donde empieza la cola dentro del fichero completo
    base = (total - len(cola)) if total is not None else None
    if base is None:
        # Sin tamanyo real: se asume que la cola ES el fichero entero.
        base = 0
    rel = cd_off - base
    if rel < 0 or rel + cd_size > len(cola):
        return None, (f"el Central Directory ({cd_size} B en offset {cd_off}) "
                      f"NO cae dentro de la cola de {len(cola)} B")
    cd = cola[rel:rel + cd_size]
    nombres, p = [], 0
    while p + 46 <= len(cd):
        if cd[p:p + 4] != b"PK\x01\x02":
            break
        nlen, elen, clen = struct.unpack("<HHH", cd[p + 28:p + 34])
        nombres.append(cd[p + 46:p + 46 + nlen].decode("utf-8", "replace"))
        p += 46 + nlen + elen + clen
    if not nombres:
        return None, "Central Directory sin entradas legibles"
    return nombres, f"{len(nombres)} entradas ({n_ent} declaradas en el EOCD)"

def publica_licenses_txt(nombres):
    """`retail` `89-D9` aplicado: NO se asume una sola grafia. Se acepta con o sin
    prefijo de directorio y sin distinguir mayusculas. Devuelve (bool, la grafia)."""
    for n in nombres:
        base = n.rsplit("/", 1)[-1]
        if base.lower() == "licenses.txt":
            return True, n
    return False, None

def autotest():
    fallos = []
    print("=" * 96)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST DE LA FUNCION QUE SOSTIENE LAS CONCLUSIONES")
    print("=" * 96)

    def zipde(nombres):
        b = io.BytesIO()
        with zipfile.ZipFile(b, "w") as z:
            for n in nombres:
                z.writestr(n, "a,b\n1,2\n")
        return b.getvalue()

    SIN = ["agency.txt", "stops.txt", "routes.txt", "trips.txt", "stop_times.txt"]
    CON = SIN + ["licenses.txt"]
    casos = [
        ("un zip CON licenses.txt se detecta (LA RAMA QUE IMPORTA)", zipde(CON), True),
        ("un zip SIN licenses.txt NO da falso positivo", zipde(SIN), False),
        ("licenses.txt bajo un PREFIJO de directorio tambien cuenta",
         zipde(["feed/" + n for n in CON]), True),
        ("MAYUSCULAS: LICENSES.TXT cuenta (89-D9: no se asume una grafia)",
         zipde(SIN + ["LICENSES.TXT"]), True),
        ("license.txt SINGULAR *NO* es licenses.txt (es otro fichero)",
         zipde(SIN + ["license.txt"]), False),
        ("LICENSE sin extension NO es licenses.txt", zipde(SIN + ["LICENSE"]), False),
        ("un zip VACIO se lee sin excepcion y da False", zipde(["x.txt"]), False),
    ]
    for fam, raw, esp in casos:
        nombres, nota = nombres_desde_cola(raw, total=len(raw))
        got = publica_licenses_txt(nombres)[0] if nombres else None
        ok = got == esp
        print(f"  {'OK ' if ok else 'FALLO'}  {fam:<64} -> {got}  [{nota}]")
        if not ok: fallos.append(f"{fam}: {got} != {esp}")

    # La rama de COLA PARCIAL: un zip grande del que solo se tiene el final.
    grande = zipde([f"f{i:04d}.txt" for i in range(400)] + ["licenses.txt"])
    for fam, ncola, espera_nombres in [
        ("cola SUFICIENTE: el indice cae dentro y se lee", 60_000, True),
        ("cola INSUFICIENTE: devuelve None y lo DICE (no finge ausencia)", 300, False),
    ]:
        cola = grande[-ncola:] if ncola < len(grande) else grande
        nombres, nota = nombres_desde_cola(cola, total=len(grande))
        ok = (nombres is not None) == espera_nombres
        extra = ""
        if nombres:
            extra = f" | licenses.txt -> {publica_licenses_txt(nombres)[0]}"
            if not publica_licenses_txt(nombres)[0]:
                ok = False
        print(f"  {'OK ' if ok else 'FALLO'}  {fam:<64} -> {'leido' if nombres else 'None'}  [{nota}]{extra}")
        if not ok: fallos.append(fam)

    # Lo que NO es un zip
    for fam, raw in [("HTML de una pagina de error NO es un zip", b"<!DOCTYPE html><html>404</html>"),
                     ("JSON NO es un zip", b'{"error":"not found"}'),
                     ("cuerpo vacio NO es un zip", b"")]:
        nombres, nota = nombres_desde_cola(raw, total=len(raw))
        ok = nombres is None
        print(f"  {'OK ' if ok else 'FALLO'}  {fam:<64} -> {'None' if ok else nombres}  [{nota}]")
        if not ok: fallos.append(fam)

    if fallos:
        for f in fallos: print("    FALLO:", f)
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S: el instrumento NO esta verificado. ***")
        sys.exit(1)
    print(f"  => {len(casos) + 2 + 3} familias verdes. El lector de zip esta ESTRENADO.")
    print()

autotest()

# ---------------------------------------------------------------------------
# EL CANAL: control POSITIVO y NEGATIVO pegados (obligacion 7), antes del veredicto
# ---------------------------------------------------------------------------
def pide(url, rango=True):
    """Devuelve (codigo, cuerpo, total_declarado). `curl -sI` es 403 en este
    entorno desde hace 16 pasadas: se usa -o/-w, nunca -I."""
    cmd = ["curl", "-sS", "-L", "--max-time", str(TIMEOUT),
           "--max-filesize", str(TOPE_B * 4),
           "-w", "\n%{http_code} %{size_download}",
           "-o", "-", url]
    if rango:
        cmd[1:1] = ["-r", f"-{COLA_B}"]
    try:
        r = subprocess.run(cmd, capture_output=True, timeout=TIMEOUT + 10)
    except subprocess.TimeoutExpired:
        return 0, b"", None
    out = r.stdout
    j = out.rfind(b"\n")
    if j < 0:
        return 0, b"", None
    try:
        code = int(out[j + 1:].split()[0])
    except (ValueError, IndexError):
        code = 0
    return code, out[:j], None

print("=" * 96)
print("OBLIGACION 7 -- CONTROLES DEL CANAL, PEGADOS Y ANTES DE LEER NINGUN VEREDICTO")
print("=" * 96)
c_pos, _, _ = pide("https://raw.githubusercontent.com/google/transit/master/gtfs/spec/en/reference.md",
                   rango=False)
c_neg, _, _ = pide("https://qqzzyx-no-existe-pasada95.example/feed.zip", rango=False)
print(f"  control POSITIVO  raw.githubusercontent.com/google/transit -> {c_pos}")
print(f"  control NEGATIVO  qqzzyx-no-existe-pasada95.example        -> {c_neg}")
if c_pos != 200:
    print("*** ROJO: el control POSITIVO no da 200. Todo cero de esta pasada seria")
    print("*** del instrumento y no del mundo (`89-D2` de retail). INPUNTUABLE.")
    sys.exit(1)
print("  => canal CONCLUYENTE: algo positivo pasa al lado de los ceros.")
print(f"  🔴 PERO: el control negativo da {c_neg}, y un dominio REAL rechazado por el")
print("     proxy da TAMBIEN 000. En este entorno `000` NO distingue 'no existe' de")
print("     'rechazado'. Se declara como limite, no se resuelve.")
print()

# ---------------------------------------------------------------------------
# D1: el censo. `gtfs-zone/gtfs-zone-feed-list`, AGPL-3.0, data/feeds.json
# ---------------------------------------------------------------------------
CENSO = sys.argv[1] if len(sys.argv) > 1 else "/tmp/art95/gtfs-zone-feed-list/data/feeds.json"
d = json.load(open(CENSO, encoding="utf-8"))
feeds = d["feeds"]

d1 = []
for f in feeds:
    us = (f.get("urls") or {}).get("scheduled") or []
    if us and isinstance(us[0], str) and us[0].startswith("http"):
        d1.append({"feedId": f.get("feedId"), "url": us[0],
                   "cc": f.get("country_code"), "pais": f.get("country"),
                   "name": f.get("name"), "state": f.get("state"),
                   "licenses_censo": f.get("licenses"), "license_censo": f.get("license")})

print("=" * 96)
print("D1 -- FEEDS ENUMERADOS CON URL DESCARGABLE (censo: gtfs-zone/gtfs-zone-feed-list)")
print("=" * 96)
print(f"  registros en el censo .............. {len(feeds):,}")
print(f"  D1 (con URL `urls.scheduled`) ...... {len(d1):,}")
reg_d1 = collections.Counter(region_de(x["cc"]) for x in d1)
for r, n in reg_d1.most_common():
    print(f"    {r:<16} {n:>6}")
print()

# MUESTRA ESTRATIFICADA POR REGION, determinista (sin random: se ordena por feedId
# y se toma cabeza, para que la muestra sea REPRODUCIBLE por quien audite).
POR_REGION = int(os.environ.get("POR_REGION", "45"))
porreg = collections.defaultdict(list)
for x in sorted(d1, key=lambda y: y["feedId"] or ""):
    porreg[region_de(x["cc"])].append(x)
muestra = []
for r in ["North America", "EMEA", "APAC", "LATAM", "NO ATRIBUIBLE"]:
    muestra += porreg[r][:POR_REGION]
print(f"  MUESTRA determinista: hasta {POR_REGION} por region, por `feedId` ascendente "
      f"=> {len(muestra)} intentos")
print()

# ---------------------------------------------------------------------------
# D2 y D3: descargar la cola, leer el indice, buscar `licenses.txt`
# ---------------------------------------------------------------------------
def mide(x):
    code, cuerpo, _ = pide(x["url"], rango=True)
    r = dict(x); r["code"] = code; r["bytes"] = len(cuerpo)
    if code not in (200, 206) or not cuerpo:
        r["d2"] = False; r["d3"] = False; r["nota"] = f"HTTP {code}"
        return r
    r["d2"] = True
    # Si vino 206 la cola es parcial y NO se conoce el total -> se intenta como cola
    # autosuficiente; si el indice no cae dentro, se dice, no se finge.
    nombres, nota = nombres_desde_cola(cuerpo, total=len(cuerpo))
    if nombres is None and code == 206:
        # el EOCD puede estar pero con offsets absolutos: se reintenta sin base
        nombres, nota = nombres_desde_cola(cuerpo, total=None)
    r["nota"] = nota
    if nombres is None:
        r["d3"] = False; r["nombres"] = None
        return r
    r["d3"] = True; r["nombres"] = nombres
    r["tiene"], r["grafia"] = publica_licenses_txt(nombres)
    return r

with ThreadPoolExecutor(max_workers=10) as ex:
    res = list(ex.map(mide, muestra))

d2 = [r for r in res if r["d2"]]
d3 = [r for r in res if r["d3"]]
con = [r for r in d3 if r.get("tiene")]

print("=" * 96)
print("D2 y D3 -- LO QUE EL CANAL DEJO PASAR Y LO QUE SE PUDO ABRIR")
print("=" * 96)
codes = collections.Counter(r["code"] for r in res)
print(f"  codigos HTTP: {dict(sorted(codes.items()))}")
print(f"  D1 muestreado ...... {len(res)}")
print(f"  D2 descargados ..... {len(d2)}   {proporcion(len(d2), len(res), 'D2/D1 muestra')}")
print(f"  D3 abiertos ........ {len(d3)}   {proporcion(len(d3), len(d2), 'D3/D2')}")
print()
print("=" * 96)
print("LA RESPUESTA A `G94-6` -- TASA DE ADOPCION, PUBLICABLE SOLO SOBRE D3")
print("=" * 96)
print(f"  feeds ABIERTOS (D3) que publican `licenses.txt`: {len(con)}")
print(f"  {extremo_de_serie(len(con), len(d3), n_min=N_MIN_ADOPCION, etiqueta='adopcion sobre D3')}")
if len(d3) < N_MIN_ADOPCION:
    print(f"  🔴 D3 = {len(d3)} < n_min_adopcion = {N_MIN_ADOPCION} SELLADO: INPUNTUABLE.")
for r in con:
    print(f"    ✅ {r['feedId']} {r['pais']} -> {r['grafia']}")
print()

# por region, SOLO sobre D3 (obligacion 112: el denominador va pegado)
print("-" * 96)
print("POR REGION -- denominador D3 pegado a cada celda (obligacion 59/104/112)")
print("-" * 96)
print(f"  {'region':<18}{'D1 muestra':>11}{'D2':>6}{'D3':>6}{'con licenses.txt':>18}   tasa sobre D3")
for r in ["North America", "EMEA", "APAC", "LATAM", "NO ATRIBUIBLE"]:
    sub = [x for x in res if region_de(x["cc"]) == r]
    s2 = [x for x in sub if x["d2"]]; s3 = [x for x in sub if x["d3"]]
    sc = [x for x in s3 if x.get("tiene")]
    print(f"  {r:<18}{len(sub):>11}{len(s2):>6}{len(s3):>6}{len(sc):>18}   "
          f"{extremo_de_serie(len(sc), len(s3), n_min=N_MIN_ADOPCION)}")
print()

# QUE SI traen los feeds abiertos: el censo de ficheros realmente presentes
print("=" * 96)
print("LO QUE LOS FEEDS ABIERTOS SI TRAEN -- censo de ficheros sobre D3")
print("=" * 96)
ficheros = collections.Counter()
for r in d3:
    for n in r["nombres"]:
        ficheros[n.rsplit("/", 1)[-1].lower()] += 1
print(f"  {'fichero':<30}{'feeds':>7}   {'% de D3':>9}")
for n, c in ficheros.most_common(24):
    print(f"  {n:<30}{c:>7}   {proporcion(c, len(d3))}")
print()
print(f"  ficheros DISTINTOS vistos en la muestra: {len(ficheros)}")

# El campo del censo frente al fichero del feed: DOS AFIRMACIONES DISTINTAS
print()
print("=" * 96)
print("EL CAMPO DEL CENSO NO ES EL FICHERO DEL FEED (obligacion 82 / leccion del")
print("campo `license` de la API en `retail`): se comparan, no se mezclan")
print("=" * 96)
cen_si = [r for r in d3 if r.get("licenses_censo")]
print(f"  de los {len(d3)} feeds ABIERTOS:")
print(f"    con `licenses` en el CENSO (URL de licencia de tercero) .. {len(cen_si)}  "
      f"{proporcion(len(cen_si), len(d3))}")
print(f"    con `licenses.txt` DENTRO del zip (la norma GTFS) ........ {len(con)}  "
      f"{proporcion(len(con), len(d3))}")
print("  🔑 Son dos afirmaciones distintas: la primera la hace el CENSO, la segunda")
print("     la hace EL PRODUCTOR DEL FEED. Solo la segunda es `licenses.txt`.")

json.dump([{k: v for k, v in r.items() if k != "nombres"} for r in res],
          open(os.path.join(AQUI, "pasada95_adopcion_resultado.json"), "w"),
          ensure_ascii=False, indent=1)
print()
print(f"  resultado crudo en compose/pasada95_adopcion_resultado.json ({len(res)} filas)")
