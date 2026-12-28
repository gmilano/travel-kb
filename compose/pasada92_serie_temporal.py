#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie temporal de la TERCERA CONCESION -- pasada 92 (travel).

Mide `92-P1`, `92-P2` y `92-P4` sobre el candidato (a) que la pasada 91 nombro:
`MobilityData/mobility-database-catalogs`, QUE ES UN REPOSITORIO GIT, de modo
que la serie temporal del campo `urls.license` se recupera SIN UNA SOLA LLAMADA
DE RED una vez clonado.

ENTRADA: el directorio del clon, por ARGUMENTO (nunca `import` desde dentro: el
clon es DATO NO CONFIABLE). Se corre con `python3 -I` desde FUERA del clon.

QUE MIDE, Y POR QUE ASI:
La 91 midio UNA FOTOGRAFIA: 0 de 3.795 con SPDX. Un cero en una fotografia no
distingue "nunca han declarado" de "estan empezando". Esta pasada muestrea EL
ULTIMO COMMIT DE CADA MES CALENDARIO y, en cada punto, reconstruye las tres
proporciones que importan:
  - SPDX      : el valor ES un identificador SPDX desnudo  -> `92-P1(a)`
  - ALGO      : el campo trae CUALQUIER valor no vacio      -> `92-P1(b)`
  - RESOLUBLE : el valor resuelve a una familia nombrada por host/ruta/nombre
y las descompone por region con `location.country_code`      -> `92-P2`.

>>> DOS ERAS DE ESQUEMA, MEDIDAS Y NO SUPUESTAS <<<
El catalogo NO ha tenido siempre la misma forma, y una serie que lo ignore
compara cosas distintas:
  era A (2022-01..2022-02): `catalogs/static/gtfs/*.json`, el codigo de pais es
         una clave DE PRIMER NIVEL (`country_code`) y `location` es una CADENA
         con el nombre de la subdivision ("Maine").
  era B (2022-02-23..hoy): `catalogs/sources/gtfs/{schedule,realtime}/*.json`,
         el codigo de pais vive en `location.country_code`.
=> `codigo_de()` prueba LAS DOS FORMAS y declara cual uso. Una serie que solo
   mirase `location.country_code` habria leido CERO regiones en la era A y lo
   habria publicado como "LATAM no existia", que es una conclusion inventada por
   el instrumento. ESTA ES LA MISMA CLASE QUE `91-D4`.

OBLIGACIONES IMPLEMENTADAS EN CODIGO (no solo en este comentario):
Obligacion  6 / 70 / 83 : autotest DENTRO, una familia por rama, salida 1, y va
  en LAS FUNCIONES QUE SOSTIENEN LAS CONCLUSIONES (`codigo_de`, `cubo_de_ruta`,
  `proporcion`), mas las 30 familias de la libreria heredada.
Obligacion 59 : vocabulario CERRADO; un codigo sin mapa NO se mete en un cubo.
Obligacion 82 : "no existe" se escribe NO EXISTE O ES PRIVADO; VACIO es estado
  propio, distinto de AUSENTE.
Obligacion 98 : una ausencia se publica CON SU CONTEO.
Obligacion 102 (91-D2): no se infiere ni una familia desde una huella.
Obligacion 104 (91, estrenada por la 92): UNA PROPORCION SE PUBLICA CON SU
  DENOMINADOR PEGADO -> `proporcion()` devuelve CADENA, no numero, y
  DENOMINADOR CERO es HUECO, no 0 %.
"""
import json, os, re, sys, subprocess, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pasada92_lector as LEC          # libreria pura, tablas de la 91 verbatim

RAIZ = sys.argv[1] if len(sys.argv) > 1 else None

def git(*args, binario=False):
    r = subprocess.run(["git", "-C", RAIZ] + list(args), capture_output=True,
                       check=True, **({} if binario else {"text": True}))
    return r.stdout

# --- las funciones que sostienen las conclusiones ---------------------------
def cubo_de_ruta(ruta):
    """schedule / realtime / None. La RUTA decide, no el contenido.
    Las dos eras tienen nombres distintos y las dos se reconocen."""
    if not ruta.endswith(".json"):
        return None
    if not ruta.startswith("catalogs/"):
        return None
    if "/realtime/" in ruta or ruta.startswith("catalogs/realtime/"):
        return "realtime"
    if ("/schedule/" in ruta or ruta.startswith("catalogs/static/")
            or ruta.startswith("catalogs/sources/gtfs/")):
        return "schedule"
    return None

def codigo_de(ficha):
    """(codigo, forma). LAS DOS ERAS, y se declara CUAL se uso.
    era B: location.country_code   |   era A: country_code de primer nivel.
    Devuelve (None, 'ninguna') si la ficha no trae codigo -- que NO es lo mismo
    que traerlo vacio, y por eso se distingue."""
    loc = ficha.get("location")
    if isinstance(loc, dict):
        cc = loc.get("country_code")
        if cc not in (None, ""):
            return (cc, "location.country_code")
        return (None, "location sin country_code")
    cc = ficha.get("country_code")
    if cc not in (None, ""):
        return (cc, "country_code (era A)")
    if isinstance(loc, str) and loc:
        # era A: `location` es el NOMBRE de la subdivision, NO un codigo.
        # Obligacion 59: un nombre de subdivision NO se convierte en region.
        return (None, "location es CADENA (era A): NO es codigo de pais")
    return (None, "ninguna")

def proporcion(num, den, etiqueta=""):
    """OBLIGACION 104: devuelve CADENA con el denominador dentro. DEN=0 es HUECO."""
    pre = f"{etiqueta}: " if etiqueta else ""
    if den == 0:
        return f"{pre}HUECO (0 fichas: sin denominador no hay proporcion)"
    return f"{pre}{num}/{den} = {100.0 * num / den:.2f} %"

def pct(num, den):
    """Solo para ORDENAR y COMPARAR. NUNCA para imprimir: imprimir usa
    `proporcion()`. Devuelve None si no hay denominador -- un HUECO no es 0.0 y
    no puede entrar en una comparacion como si lo fuera."""
    return None if den == 0 else 100.0 * num / den

def autotest():
    casos_cubo = [
        ("era B schedule", "catalogs/sources/gtfs/schedule/x.json", "schedule"),
        ("era B realtime", "catalogs/sources/gtfs/realtime/x.json", "realtime"),
        ("era A static", "catalogs/static/gtfs/mdb-src-x.json", "schedule"),
        ("era A realtime", "catalogs/realtime/gtfs/x.json", "realtime"),
        ("el esquema NO es una ficha", "schemas/static_source_schema.json", None),
        ("un fichero fuera de catalogs NO es ficha", "tests/x.json", None),
        ("un .py dentro de catalogs NO es ficha", "catalogs/sources/x.py", None),
        ("realtime gana a schedule si la ruta trae los dos",
         "catalogs/sources/gtfs/schedule/realtime/x.json", "realtime"),
    ]
    casos_cod = [
        ("era B: location.country_code", {"location": {"country_code": "FR"}}, "FR"),
        ("era B con country_code vacio => sin codigo",
         {"location": {"country_code": ""}}, None),
        ("era B sin la clave => sin codigo", {"location": {}}, None),
        ("era A: country_code de primer nivel", {"country_code": "US"}, "US"),
        ("era A: location CADENA no es codigo (91-D4, clase)",
         {"location": "Maine", "country_code": "US"}, "US"),
        ("era A: location CADENA y SIN country_code => sin codigo, NO 'Maine'",
         {"location": "Maine"}, None),
        ("ficha vacia => sin codigo", {}, None),
        ("era B gana a era A si estan las dos",
         {"location": {"country_code": "BR"}, "country_code": "US"}, "BR"),
    ]
    casos_prop = [
        ("proporcion normal lleva denominador PEGADO", 10, 1381, "10/1381 = 0.72 %"),
        ("el 0 % con denominador vivo NO es hueco", 0, 3795, "0/3795 = 0.00 %"),
        ("DENOMINADOR CERO es HUECO, no 0 %", 0, 0,
         "HUECO (0 fichas: sin denominador no hay proporcion)"),
        ("el 100 % tambien lleva denominador", 131, 131, "131/131 = 100.00 %"),
    ]
    casos_pct = [
        ("pct devuelve None con denominador 0 (un HUECO no compara)", 0, 0, None),
        ("pct devuelve float con denominador vivo", 1, 4, 25.0),
    ]
    fallos = []
    print("=" * 100)
    print("OBLIGACION 6/70 + 83 -- AUTOTEST DE LAS FUNCIONES QUE SOSTIENEN LAS CONCLUSIONES")
    print("=" * 100)
    n_lib = LEC.autotest(verboso=False)
    print(f"  OK   [libreria heredada de la 91] {n_lib} familias verdes "
          f"(`clasifica` + `region_de`), sin divergencia entre las dos copias")
    for fam, ruta, esp in casos_cubo:
        got = cubo_de_ruta(ruta); ok = got == esp
        print(f"  {'OK ' if ok else 'FALLO'}  [cubo_de_ruta] {fam:<58} -> {got}")
        if not ok: fallos.append(f"cubo_de_ruta({ruta!r}) = {got}, esperado {esp}  [{fam}]")
    for fam, ficha, esp in casos_cod:
        got, forma = codigo_de(ficha); ok = got == esp
        print(f"  {'OK ' if ok else 'FALLO'}  [codigo_de] {fam:<61} -> {got} ({forma})")
        if not ok: fallos.append(f"codigo_de({ficha!r}) = {got}, esperado {esp}  [{fam}]")
    for fam, nu, de, esp in casos_prop:
        got = proporcion(nu, de); ok = got == esp
        print(f"  {'OK ' if ok else 'FALLO'}  [proporcion] {fam:<60} -> {got!r}")
        if not ok: fallos.append(f"proporcion({nu},{de}) = {got!r}, esperado {esp!r}  [{fam}]")
    for fam, nu, de, esp in casos_pct:
        got = pct(nu, de); ok = got == esp
        print(f"  {'OK ' if ok else 'FALLO'}  [pct] {fam:<67} -> {got}")
        if not ok: fallos.append(f"pct({nu},{de}) = {got}, esperado {esp}  [{fam}]")
    n = (len(casos_cubo) + len(casos_cod) + len(casos_prop) + len(casos_pct))
    if fallos:
        print()
        for f in fallos: print(f"    FALLO: {f}")
        print(f"*** {len(fallos)} FAMILIA/S ROTA/S de {n}+{n_lib}: el instrumento NO esta verificado. ***")
        sys.exit(1)
    print(f"  => {n} familias propias + {n_lib} heredadas = {n+n_lib} verdes. ESTRENADO.")
    print()

autotest()
if not RAIZ:
    print("sin clon: solo autotest. Uso: pasada92_serie_temporal.py <dir del clon>")
    sys.exit(0)

# --- muestreo: EL ULTIMO COMMIT DE CADA MES CALENDARIO ----------------------
print("=" * 100)
print("MUESTREO: el ULTIMO commit de cada mes calendario que toca `catalogs/`")
print("=" * 100)
log = git("log", "--reverse", "--format=%H %ad", "--date=short", "--", "catalogs")
por_mes = {}
for linea in log.strip().split("\n"):
    if not linea.strip():
        continue
    h, fecha = linea.split()
    por_mes[fecha[:7]] = (h, fecha)          # el ULTIMO de cada mes sobreescribe
meses = sorted(por_mes)
print(f"  commits que tocan `catalogs/`: {len(log.strip().splitlines()):,}")
print(f"  meses con al menos un commit  : {len(meses)}  ({meses[0]} .. {meses[-1]})")

def fichas_en(commit):
    """Devuelve {cubo: [ficha, ...]} y la lista de rutas rotas.
    Lee TODOS los blobs en UN SOLO proceso con `git cat-file --batch`."""
    arbol = git("ls-tree", "-r", "--name-only", commit)
    rutas = [r for r in arbol.split("\n") if cubo_de_ruta(r)]
    out = {"schedule": [], "realtime": []}
    rotas = []
    if not rutas:
        return out, rotas
    pet = "".join(f"{commit}:{r}\n" for r in rutas)
    p = subprocess.run(["git", "-C", RAIZ, "cat-file", "--batch"],
                       input=pet.encode(), capture_output=True, check=True)
    buf = p.stdout
    pos = 0
    for r in rutas:
        nl = buf.index(b"\n", pos)
        cab = buf[pos:nl].decode(errors="replace").split()
        if len(cab) < 3:                      # "missing" u otra cabecera corta
            pos = nl + 1
            rotas.append((r, "cabecera: " + " ".join(cab)))
            continue
        tam = int(cab[2])
        cuerpo = buf[nl + 1: nl + 1 + tam]
        pos = nl + 1 + tam + 1                # +1 por el \n final del batch
        try:
            d = json.loads(cuerpo.decode("utf-8"))
        except Exception as e:
            rotas.append((r, f"{type(e).__name__}: {e}"))
            continue
        if isinstance(d, dict):
            out[cubo_de_ruta(r)].append(d)
        else:
            rotas.append((r, "el JSON no es un objeto"))
    return out, rotas

def mide(fichas):
    """Las tres proporciones + el reparto regional. Devuelve contadores crudos:
    quien imprime usa `proporcion()`, de modo que ningun porcentaje sale de aqui
    separado de su denominador (obligacion 104)."""
    c = {"n": len(fichas), "spdx": 0, "algo": 0, "resoluble": 0,
         "ausente": 0, "vacio": 0, "url": 0, "otro": 0, "con_region": 0}
    reg = {r: {"n": 0, "algo": 0, "spdx": 0, "resoluble": 0}
           for r in ("North America", "EMEA", "APAC", "LATAM")}
    sin_mapa = collections.Counter()
    formas = collections.Counter()
    for f in fichas:
        clase, val, fam = LEC.clasifica(f.get("urls"))
        c[clase.lower()] = c.get(clase.lower(), 0) + 1
        algo = clase in ("SPDX", "URL", "OTRO")
        if algo: c["algo"] += 1
        if clase == "SPDX": c["spdx"] += 1
        if fam: c["resoluble"] += 1
        cc, forma = codigo_de(f)
        formas[forma] += 1
        r = LEC.region_de(cc)
        if r is None:
            if cc: sin_mapa[str(cc).strip().upper()] += 1
            continue
        c["con_region"] += 1
        reg[r]["n"] += 1
        if algo: reg[r]["algo"] += 1
        if clase == "SPDX": reg[r]["spdx"] += 1
        if fam: reg[r]["resoluble"] += 1
    return c, reg, sin_mapa, formas

print()
print("=" * 100)
print("`92-P1` -- LA SERIE DEL CAMPO `urls.license` EN `schedule`, UN PUNTO POR MES")
print("=" * 100)
print(f"  {'mes':<9}{'commit':<10}{'fichas':>8}{'ALGO':>8}{'%ALGO':>8}{'SPDX':>7}"
      f"{'%SPDX':>8}{'RESOL':>7}{'%RESOL':>8}  {'AUSENTE':>8}{'VACIO':>7}")
serie = []
serie_rt = []
rotas_todas = []
for m in meses:
    h, fecha = por_mes[m]
    cubos, rotas = fichas_en(h)
    rotas_todas += [(m, r, e) for r, e in rotas]
    c, reg, sin_mapa, formas = mide(cubos["schedule"])
    crt, regrt, _, formasrt = mide(cubos["realtime"])
    serie.append((m, h, c, reg, sin_mapa, formas))
    serie_rt.append((m, h, crt, formasrt))
    pa, ps, pr = pct(c["algo"], c["n"]), pct(c["spdx"], c["n"]), pct(c["resoluble"], c["n"])
    f = lambda v: "   HUECO" if v is None else f"{v:>7.2f}%"
    print(f"  {m:<9}{h[:8]:<10}{c['n']:>8}{c['algo']:>8}{f(pa)}{c['spdx']:>7}{f(ps)}"
          f"{c['resoluble']:>7}{f(pr)}  {c['ausente']:>8}{c['vacio']:>7}")

print()
print("  --- VEREDICTO DE `92-P1`, cláusula por cláusula ---")
pts = [s for s in serie if s[2]["n"] > 0]
print(f"  puntos de muestreo con fichas: {len(pts)}  (la cláusula 3 pide >= 3)")
spdx_total = sum(s[2]["spdx"] for s in pts)
print(f"  (a) SPDX en TODOS los puntos  : suma de SPDX sobre toda la serie = {spdx_total}")
print(f"      => {'ACIERTA: cero en todos los puntos' if spdx_total == 0 else 'FALSADA: algun punto trae SPDX'}")
if pts:
    p0, pz = pts[0], pts[-1]
    a0 = pct(p0[2]["algo"], p0[2]["n"]); az = pct(pz[2]["algo"], pz[2]["n"])
    print(f"  (b) ALGO primer punto ({p0[0]}): {proporcion(p0[2]['algo'], p0[2]['n'])}")
    print(f"      ALGO ultimo punto ({pz[0]}): {proporcion(pz[2]['algo'], pz[2]['n'])}")
    print(f"      => {'ACIERTA: crece estrictamente' if az > a0 else 'FALSADA: no crece estrictamente'}"
          f"  (delta {az - a0:+.2f} puntos porcentuales)")

print()
print("=" * 100)
print("`92-P4` -- EL SUBCATALOGO DE TIEMPO REAL: ¿LLEVO `location` ALGUNA VEZ?")
print("=" * 100)
print(f"  {'mes':<9}{'fichas rt':>10}{'con codigo de pais':>20}   formas de codigo observadas")
nunca = True
for m, h, crt, formasrt in serie_rt:
    if crt["n"] == 0:
        continue
    con = crt["con_region"]
    if con > 0:
        nunca = False
    fr = ", ".join(f"{k}={v}" for k, v in formasrt.most_common(3))
    print(f"  {m:<9}{crt['n']:>10}{con:>20}   {fr}")
print(f"  => {'ACIERTA: 0 fichas de tiempo real con region en TODOS los puntos' if nunca else 'FALSADA: hubo region y se perdio'}")

print()
print("=" * 100)
print("`92-P2` -- LA SERIE POR REGION (atribucion de la FUENTE, obligacion 59)")
print("=" * 100)
REGS = ("North America", "EMEA", "APAC", "LATAM")
print(f"  {'mes':<9}" + "".join(f"{r[:13]:>26}" for r in REGS))
print(f"  {'':<9}" + "".join(f"{'(algo/n = %)':>26}" for r in REGS))
for m, h, c, reg, sin_mapa, formas in serie:
    if c["n"] == 0:
        continue
    celdas = ""
    for r in REGS:
        d = reg[r]
        celdas += f"{proporcion(d['algo'], d['n']):>26}" if d["n"] else f"{'HUECO':>26}"
    print(f"  {m:<9}{celdas}")

print()
print("  --- VEREDICTO DE `92-P2`, cláusula por cláusula ---")
if pts:
    p0, pz = pts[0], pts[-1]
    print(f"  primer punto con fichas: {p0[0]}   ultimo: {pz[0]}")
    deltas = {}
    for r in REGS:
        a = pct(p0[3][r]["algo"], p0[3][r]["n"])
        b = pct(pz[3][r]["algo"], pz[3][r]["n"])
        deltas[r] = None if (a is None or b is None) else b - a
        ta = proporcion(p0[3][r]['algo'], p0[3][r]['n']) if p0[3][r]["n"] else "HUECO"
        tb = proporcion(pz[3][r]['algo'], pz[3][r]['n']) if pz[3][r]["n"] else "HUECO"
        d = "HUECO (no comparable)" if deltas[r] is None else f"{deltas[r]:+.2f} pp"
        print(f"    {r:<15} {ta:<34} -> {tb:<34}  delta {d}")
    na = deltas["North America"]
    otras = [r for r in REGS if r != "North America"
             and deltas[r] is not None and deltas[r] > 1.0]
    print(f"  cl.1 North America <= 1 pp : "
          f"{'HUECO' if na is None else ('SI (' + f'{na:+.2f}' + ' pp)' if na <= 1.0 else 'NO (' + f'{na:+.2f}' + ' pp)')}")
    print(f"  cl.2 alguna otra > 1 pp    : {'SI -> ' + ', '.join(otras) if otras else 'NO'}")
    print(f"  cl.3 atribucion recuperable en el primer punto: "
          f"{'SI' if p0[2]['con_region'] > 0 else 'NO -> HUECO, INPUNTUABLE'}"
          f"  ({p0[2]['con_region']} de {p0[2]['n']} fichas con region)")

print()
print("=" * 100)
print("HIGIENE DEL INSTRUMENTO: lo que NO entro en ningun cubo, impreso (obligacion 59/82)")
print("=" * 100)
ult = serie[-1]
print(f"  en el ultimo punto ({ult[0]}): formas de codigo de pais observadas")
for k, v in ult[5].most_common():
    print(f"    {v:>6}  {k}")
if ult[4]:
    print(f"  codigos SIN MAPA en el ultimo punto (NO se metieron en ningun cubo):")
    for k, v in ult[4].most_common(12):
        print(f"    {v:>6}  {k!r}")
else:
    print("  codigos sin mapa en el ultimo punto: NINGUNO")
print(f"  ficheros JSON ILEGIBLES en toda la serie: {len(rotas_todas)}")
for m, r, e in rotas_todas[:8]:
    print(f"    {m}  {r}  -> {e[:70]}")

print()
print("=" * 100)
print("ADDENDUM -- LA SERIE **RESOLUBLE** POR REGION: no es la misma pregunta que ALGO.")
print("  `algo`      = el campo trae un valor  (mide si ALGUIEN LO RELLENA)")
print("  `resoluble` = el valor resuelve a una familia nombrada (mide si SIRVE DE ALGO)")
print("  La 91 midio el SUELO norteamericano en 10/1381 = 0,72 %: eso es RESOLUBLE, no ALGO.")
print("=" * 100)
print(f"  {'mes':<9}" + "".join(f"{r[:13]:>26}" for r in REGS))
for m, h, c, reg, sin_mapa, formas in serie:
    if c["n"] == 0:
        continue
    celdas = ""
    for r in REGS:
        d = reg[r]
        celdas += f"{proporcion(d['resoluble'], d['n']):>26}" if d["n"] else f"{'HUECO':>26}"
    print(f"  {m:<9}{celdas}")

print()
print("=" * 100)
print("LA MISMA COMPARACION, PERO DESDE EL PRIMER PUNTO CON DENOMINADOR DE VERDAD")
print("  NO ES EL VEREDICTO SELLADO -- es la lectura que el veredicto sellado no puede dar,")
print("  y se publica APARTE para no confundir una cosa con la otra (obligacion 92).")
print("=" * 100)
UMBRAL = 100
reales = [s for s in serie if s[2]["n"] >= UMBRAL]
if reales:
    p0r, pzr = reales[0], reales[-1]
    print(f"  primer punto con >= {UMBRAL} fichas: {p0r[0]} (n={p0r[2]['n']})   ultimo: {pzr[0]} (n={pzr[2]['n']})")
    for et, clave in (("ALGO", "algo"), ("RESOLUBLE", "resoluble")):
        a = pct(p0r[2][clave], p0r[2]["n"]); b = pct(pzr[2][clave], pzr[2]["n"])
        print(f"    GLOBAL {et:<10} {proporcion(p0r[2][clave], p0r[2]['n']):<28} -> "
              f"{proporcion(pzr[2][clave], pzr[2]['n']):<28} delta {b - a:+.2f} pp")
    for r in REGS:
        d0, dz = p0r[3][r], pzr[3][r]
        for et, clave in (("ALGO", "algo"), ("RESOL", "resoluble")):
            if d0["n"] and dz["n"]:
                a = pct(d0[clave], d0["n"]); b = pct(dz[clave], dz["n"])
                print(f"    {r:<15} {et:<6} {proporcion(d0[clave], d0['n']):<28} -> "
                      f"{proporcion(dz[clave], dz['n']):<28} delta {b - a:+.2f} pp")
            else:
                print(f"    {r:<15} {et:<6} HUECO en un extremo: NO COMPARABLE")
