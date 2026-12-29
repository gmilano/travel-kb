#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Canal ESPEJO -- pasada 95 (travel). Segundo canal para `G94-6`.

POR QUE EXISTE ESTE SEGUNDO INSTRUMENTO, Y POR QUE NO SUSTITUYE AL PRIMERO.
`pasada95_censo_adopcion.py` midio el canal DIRECTO (la URL del productor, dominio
de agencia de transporte) y dio `D2/D1 = 11/225 = 4,89 %`: `95-P1` ACERTO. Pero
`D3 = 5 < n_min_adopcion = 30` SELLADO, asi que `95-P2` quedaba INPUNTUABLE y la
nominacion `G94-6` sin contestar.

OBLIGACION 82, QUE ESTA KB YA COMPRO CARA EN LA 94: "DENEGADO" ES "DENEGADO POR
ESA RUTA". Antes de declarar un canal muerto, pruebense las rutas que NO son la
obvia. La ruta no obvia existe y estaba en el propio artefacto: las 2.650 fuentes
`schedule` del catalogo traen `urls.latest`, un ESPEJO alojado por MobilityData en
UN SOLO host (`storage.googleapis.com`) que este entorno SI alcanza (200,
`application/zip`, verificado antes de escribir este fichero).

🔴 LOS DENOMINADORES SON OTROS Y SE LLAMAN DISTINTO (obligacion 112). No se
mezclan con los del primer instrumento:
  D1' = fuentes `schedule` del catalogo con `urls.latest`
  D2' = espejos descargados con exito
  D3' = espejos ABIERTOS y con su tabla de contenidos leida
Este canal mide EL ESPEJO, no el feed del productor. Un espejo puede diferir del
original; lo que se afirma es lo que publica EL ESPEJO, y se dice asi.

🔴 LIMITE DEL CANAL, MEDIDO: el proxy de este entorno NO REENVIA `Range`. Las dos
formas del endpoint (`/storage/v1/b/.../o/...?alt=media` y `/mdb-latest/...`)
devuelven 200 con el cuerpo ENTERO ante `-r -262144`. => No se puede leer solo el
indice: hay que bajar el zip y se acota con `--max-filesize`. Un feed por encima
del tope es NO LEIDO, que es una clase propia y NO "sin licenses.txt".

OBLIGACIONES: 7 (controles pegados) · 10 (cuenta cruda) · 59 (no atribuible es
clase) · 82 (ausencia de fichero != ausencia de declaracion) · 104 · 106 ·
114 (lector de zip y proporciones heredados COMO CODIGO del instrumento 1).
"""
import json, glob, os, sys, re, collections, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
# Obligacion 114: el lector de zip y las proporciones se heredan COMO CODIGO.
_s1 = open(os.path.join(AQUI, "pasada95_censo_adopcion.py"), encoding="utf-8").read()
_her = _s1[_s1.index("def nombres_desde_cola("):_s1.index("def autotest():")]
_sv = open(os.path.join(AQUI, "pasada95_sonda_virginidad.py"), encoding="utf-8").read()
_prop = _sv[_sv.index("def proporcion("):_sv.index("# ------------------------------"
                                                   "---------------------------------------------")]
assert _her.count("def nombres_desde_cola") == 1 and _her.count("def publica_licenses_txt") == 1
assert _prop.count("def extremo_de_serie") == 1
import struct  # lo necesita el bloque heredado
exec(compile(_prop + _her, "<heredado-pasada95>", "exec"))
assert publica_licenses_txt(["a/licenses.txt"])[0] is True
assert publica_licenses_txt(["license.txt"])[0] is False
assert "INPUNTUABLE" in extremo_de_serie(1, 2)
print("herencia COMO CODIGO verificada con assert: nombres_desde_cola, "
      "publica_licenses_txt, proporcion, extremo_de_serie")

TOPE_B = 60_000_000
TIMEOUT = 70
N_MIN_ADOPCION = 30     # EL MISMO umbral sellado en el sobre. No se relaja.

APAC = set("JP KR CN TW HK MO SG MY TH VN PH ID IN PK BD LK NP AU NZ KH LA MN FJ PG "
           "NC PF GU MP AS WS TO VU SB KZ UZ KG TJ TM AF BT MV BN TL".split())
LATAM = set("MX GT BZ SV HN NI CR PA CO VE EC PE BO CL AR UY PY BR CU DO HT JM TT "
            "BB BS GY SR GF PR AW CW SX BQ KY AI AG DM GD KN LC VC MS TC VG VI GP MQ".split())
NA = set("US CA BM PM GL".split())

def region_de(cc):
    if not cc: return "NO ATRIBUIBLE"
    cc = cc.strip().upper()
    if cc in NA: return "North America"
    if cc in LATAM: return "LATAM"
    if cc in APAC: return "APAC"
    if re.fullmatch(r'[A-Z]{2}', cc): return "EMEA"
    return "NO ATRIBUIBLE"

CAT = sys.argv[1]
fuentes = []
for f in sorted(glob.glob(os.path.join(CAT, "catalogs/sources/gtfs/schedule/*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    u = (d.get("urls") or {})
    if u.get("latest"):
        fuentes.append({"id": d.get("mdb_source_id"), "url": u["latest"],
                        "cc": ((d.get("location") or {}).get("country_code")),
                        "prov": d.get("provider"), "name": d.get("name"),
                        "url_licencia_catalogo": u.get("license")})

print("=" * 96)
print("D1' -- FUENTES `schedule` DEL CATALOGO CON ESPEJO `urls.latest`")
print("=" * 96)
print(f"  ficheros `schedule` con `urls.latest` ... {len(fuentes):,}")
for r, n in collections.Counter(region_de(x["cc"]) for x in fuentes).most_common():
    print(f"    {r:<16} {n:>6}")

POR_REGION = int(os.environ.get("POR_REGION", "22"))
porreg = collections.defaultdict(list)
for x in sorted(fuentes, key=lambda y: y["id"] or 0):
    porreg[region_de(x["cc"])].append(x)
muestra = []
for r in ["North America", "EMEA", "APAC", "LATAM", "NO ATRIBUIBLE"]:
    muestra += porreg[r][:POR_REGION]
print(f"\n  MUESTRA determinista por `mdb_source_id` ascendente, hasta {POR_REGION} "
      f"por region => {len(muestra)} intentos")

print()
print("=" * 96)
print("OBLIGACION 7 -- CONTROLES DEL CANAL, PEGADOS Y ANTES DEL VEREDICTO")
print("=" * 96)
def crudo(url, tope=TOPE_B, t=TIMEOUT):
    """`curl -sI` es 403 en este entorno desde hace 16 pasadas: -o/-w, nunca -I."""
    fd, tmp = tempfile.mkstemp(suffix=".zip"); os.close(fd)
    try:
        r = subprocess.run(["curl", "-sS", "-L", "--max-time", str(t),
                            "--max-filesize", str(tope), "-o", tmp,
                            "-w", "%{http_code} %{size_download}", url],
                           capture_output=True, text=True, timeout=t + 20)
        p = (r.stdout or "0 0").split()
        code = int(p[0]) if p and p[0].isdigit() else 0
        body = open(tmp, "rb").read() if os.path.getsize(tmp) else b""
        return code, body
    except Exception:
        return 0, b""
    finally:
        try: os.unlink(tmp)
        except OSError: pass

c_pos, b_pos = crudo("https://storage.googleapis.com/mdb-latest/"
                     "us-new-york-mta-new-york-city-transit-mta-gtfs-510.zip")
c_neg, _ = crudo("https://qqzzyx-no-existe-pasada95.example/feed.zip", t=15)
n_pos, nota_pos = nombres_desde_cola(b_pos, total=len(b_pos)) if b_pos else (None, "sin cuerpo")
print(f"  control POSITIVO  mdb-latest/us-new-york-mta...  -> HTTP {c_pos}, "
      f"{len(b_pos):,} B, indice: {nota_pos}")
print(f"  control NEGATIVO  qqzzyx-no-existe-pasada95      -> HTTP {c_neg}")
if c_pos != 200 or n_pos is None:
    print("*** ROJO: control POSITIVO caido. Todo cero seria del instrumento (`89-D2`).")
    sys.exit(1)
print("  => canal CONCLUYENTE.")
print()

def mide(x):
    code, body = crudo(x["url"])
    r = dict(x); r["code"] = code; r["bytes"] = len(body)
    if code != 200 or not body:
        r["d2"] = False; r["d3"] = False
        r["nota"] = f"HTTP {code}" + (" (cuerpo vacio o por encima del tope)" if code == 200 else "")
        return r
    r["d2"] = True
    nombres, nota = nombres_desde_cola(body, total=len(body))
    r["nota"] = nota
    if nombres is None:
        r["d3"] = False; r["nombres"] = None; return r
    r["d3"] = True; r["nombres"] = nombres
    r["tiene"], r["grafia"] = publica_licenses_txt(nombres)
    return r

with ThreadPoolExecutor(max_workers=8) as ex:
    res = list(ex.map(mide, muestra))

d2 = [r for r in res if r["d2"]]
d3 = [r for r in res if r["d3"]]
con = [r for r in d3 if r.get("tiene")]

print("=" * 96)
print("D2' y D3' -- EL ESPEJO")
print("=" * 96)
print(f"  codigos HTTP: {dict(sorted(collections.Counter(r['code'] for r in res).items()))}")
print(f"  D1' muestreado .... {len(res)}")
print(f"  D2' descargados ... {len(d2)}   {proporcion(len(d2), len(res), chr(39).join(['D2', '/D1', ' muestra']))}")
print(f"  D3' abiertos ...... {len(d3)}   {proporcion(len(d3), len(d2), 'D3/D2')}")
print(f"  bytes totales bajados: {sum(r['bytes'] for r in res):,}")
print()
print("=" * 96)
print("LA RESPUESTA A `G94-6` POR EL CANAL ESPEJO")
print("=" * 96)
print(f"  espejos ABIERTOS (D3') que publican `licenses.txt`: {len(con)}")
print(f"  {extremo_de_serie(len(con), len(d3), n_min=N_MIN_ADOPCION, etiqueta='adopcion sobre D3 (espejo)')}")
for r in con:
    print(f"    ✅ {r['id']} {r['cc']} {r['prov']} -> {r['grafia']}")
print()
print("-" * 96)
print("POR REGION -- denominador D3' PEGADO a cada celda (obligacion 59/104/112)")
print("-" * 96)
print(f"  {'region':<18}{'D1 mues':>8}{'D2':>5}{'D3':>5}{'con lic.txt':>13}   tasa sobre D3'")
for r in ["North America", "EMEA", "APAC", "LATAM", "NO ATRIBUIBLE"]:
    sub = [x for x in res if region_de(x["cc"]) == r]
    s2 = [x for x in sub if x["d2"]]; s3 = [x for x in sub if x["d3"]]
    sc = [x for x in s3 if x.get("tiene")]
    print(f"  {r:<18}{len(sub):>8}{len(s2):>5}{len(s3):>5}{len(sc):>13}   "
          f"{extremo_de_serie(len(sc), len(s3), n_min=N_MIN_ADOPCION)}")
print()
print("=" * 96)
print("CENSO DE FICHEROS SOBRE D3' -- QUE TRAE DE VERDAD UN FEED GTFS")
print("=" * 96)
fich = collections.Counter()
for r in d3:
    for n in r["nombres"]:
        b = n.rsplit("/", 1)[-1].lower()
        if b: fich[b] += 1
print(f"  {'fichero':<30}{'feeds':>7}   proporcion sobre D3'")
for n, c in fich.most_common(30):
    print(f"  {n:<30}{c:>7}   {proporcion(c, len(d3))}")
print(f"\n  ficheros DISTINTOS: {len(fich)}")
# Los ficheros de la NORMA que SI son opcionales, para situar `licenses.txt`
print()
print("  SITUANDO `licenses.txt` ENTRE LOS OPCIONALES DE LA NORMA (contexto, no tasa):")
for opc in ["licenses.txt", "feed_info.txt", "shapes.txt", "frequencies.txt",
            "transfers.txt", "fare_attributes.txt", "pathways.txt", "levels.txt",
            "translations.txt", "attributions.txt", "areas.txt", "timeframes.txt"]:
    print(f"    {opc:<22}{fich.get(opc, 0):>5}   {proporcion(fich.get(opc, 0), len(d3))}")

json.dump([{k: v for k, v in r.items() if k != "nombres"} for r in res],
          open(os.path.join(AQUI, "pasada95_espejo_resultado.json"), "w"),
          ensure_ascii=False, indent=1)
print(f"\n  resultado crudo en compose/pasada95_espejo_resultado.json ({len(res)} filas)")
