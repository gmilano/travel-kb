#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""120-P2: los 20 adaptadores de `otaip` SIN money-path propio, cruzados con
`docs/architecture/ADAPTER_STATUS.md` -> tabla adaptador x capacidad x ensayo.

Nominacion 2 de la 119. Los 20 estan SELLADOS POR NOMBRE en
`compose/predictions_pasada120.md` y se releen de `pasada119_cobertura_v2.json`.

Cotas selladas:
  120-P2 : >= 15 de los 20 con `Book` IMPLEMENTADA (no `Pending`)
  120-P2a: >= 1 de los 20 AUSENTE del fichero (la 119 leyo 12 `TCK verified` + 2
           `Pending` = 14 celdas, que no alcanza para 27 adaptadores)

ANCLAJE (118-D3, 143): la fila NO se liga por el nombre de pantalla sino por el
DIRECTORIO. En la tabla standalone el directorio viene literal en la celda `Package`
(`packages/adapters/<dir>/`). En la tabla Connect no hay celda de paquete: se deriva
con una REGLA DECLARADA y se EXIGE que el directorio exista en el arbol.
AVISO: CERO TESTS EJECUTADOS. Todo recuento de ensayos es ESTATICO.
"""
import json, os, re, sys

RAIZ  = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARBOL = "/tmp/otaip-clone/otaip"
STATUS = os.path.join(ARBOL, "docs/architecture/ADAPTER_STATUS.md")

cob = json.load(open(os.path.join(RAIZ, "compose/pasada119_cobertura_v2.json"), encoding='utf-8'))
LOS_20 = sorted(cob["adaptadores_que_LLAMAN_AL_TCK"]["quienes"])
LOS_7  = sorted(cob["adaptadores_con_ensayo_money_path_PROPIO"]["quienes"])
assert len(LOS_20) == 20 and len(LOS_7) == 7

txt = open(STATUS, encoding='utf-8').read()
lineas = txt.splitlines()

def filas_de_tabla(desde, hasta):
    out = []
    for l in lineas[desde:hasta]:
        if l.startswith('|') and not re.match(r'^\|[\s:|-]+\|$', l):
            celdas = [c.strip() for c in l.strip().strip('|').split('|')]
            out.append(celdas)
    return out

def seccion(titulo):
    for i, l in enumerate(lineas):
        if l.strip() == titulo: return i
    return None

i_stand = seccion("## Standalone Adapters")
i_conn  = seccion("## Connect Framework Adapters")
i_pay   = seccion("## Payment Providers & B2B VCC Adapters")
i_chan  = seccion("## Channel Generators")

t_stand = filas_de_tabla(i_stand, i_conn)
t_conn  = filas_de_tabla(i_conn, i_pay)
cab_stand, cab_conn = t_stand[0], t_conn[0]
f_stand, f_conn = t_stand[1:], t_conn[1:]

# --- enlace por DIRECTORIO ---
RE_PKGDIR = re.compile(r'packages/adapters/([a-z0-9-]+)/')
enlace = {}      # dir -> {tabla, fila, Book, ...}
no_enlazadas = []
for celdas in f_stand:
    m = RE_PKGDIR.search(celdas[cab_stand.index("Package")])
    if not m:
        no_enlazadas.append(celdas[0]); continue
    d = m.group(1)
    enlace[d] = {"tabla": "Standalone", "nombre_de_pantalla": celdas[0],
                 "Book": celdas[cab_stand.index("Book")],
                 "Status": celdas[cab_stand.index("Status")]}

# regla DECLARADA para la tabla Connect: primer token alfanumerico en minusculas
def dir_connect(nombre):
    """120-D1: la regla DECLARADA es «PRIMER TOKEN»; la primera implementacion tomaba
    todo lo anterior al parentesis y devolvia `accelyaflx` para «Accelya FLX (NDC)»,
    un directorio que no existe => la fila quedaba SIN ENLAZAR y `120-P2a` salia
    ACIERTO por un fallo de MI operador, no por el fichero."""
    base = nombre.split('(')[0].split('/')[0].strip().lower()
    primer_token = base.split()[0] if base.split() else base
    return re.sub(r'[^a-z0-9]', '', primer_token)
DIR_CONN = os.path.join(ARBOL, "packages/connect/src/suppliers")
for celdas in f_conn:
    d = dir_connect(celdas[0])
    existe = os.path.isdir(os.path.join(DIR_CONN, d))
    if not existe:
        no_enlazadas.append(celdas[0]); continue
    enlace[d] = {"tabla": "Connect", "nombre_de_pantalla": celdas[0],
                 "Book": celdas[cab_conn.index("Book")],
                 "Status": "(la tabla Connect no tiene columna Status; "
                           "la seccion declara: library / sandbox-tested with mocks "
                           "-- not supplier-certified in CI)"}

# --- CONTROLES EN LOS DOS SENTIDOS (obligacion 140), ANTES de leer veredicto ---
CONTROLES = {
  "filas_standalone": len(f_stand),
  "filas_connect": len(f_conn),
  "suman_27": len(f_stand) + len(f_conn) == 27,
  "enlazadas_por_directorio": len(enlace),
  "sin_enlazar": no_enlazadas,
  "positivo_siteminder_es_Pending": enlace.get("siteminder", {}).get("Book", "").startswith("Pending"),
  "negativo_mews_no_es_Pending": not enlace.get("mews", {}).get("Book", "").startswith("Pending"),
  "positivo_todos_los_dirs_existen": all(
      os.path.isdir(os.path.join(ARBOL, "packages/adapters", d)) or
      os.path.isdir(os.path.join(DIR_CONN, d)) for d in enlace),
  "negativo_dir_inventado_no_existe": not os.path.isdir(os.path.join(DIR_CONN, "noexiste120")),
}
CONTROLES["ENLAZA_LAS_27"] = (len(enlace) == 27 and not no_enlazadas)
if not (CONTROLES["positivo_siteminder_es_Pending"] and CONTROLES["negativo_mews_no_es_Pending"]
        and CONTROLES["positivo_todos_los_dirs_existen"] and CONTROLES["ENLAZA_LAS_27"]):
    print(json.dumps({"ABORTADO": "controles no sostienen el enlace", "CONTROLES": CONTROLES},
                     ensure_ascii=False, indent=1)); sys.exit(1)

# --- cruce con el ARBOL: ensayos por adaptador (ESTATICO) ---
RE_TCK = re.compile(r'\brun(?:Adapter|Lodging(?:Adapter)?|PaymentProvider)Tck\b')
RE_CASO = re.compile(r'^\s*(?:it|test)\s*(?:\.\w+)?\s*\(', re.M)
def arbol_de(d):
    for base in (os.path.join(ARBOL, "packages/adapters", d), os.path.join(DIR_CONN, d)):
        if os.path.isdir(base): return base
    return None
def ensayos(d):
    base = arbol_de(d)
    if not base: return {"dir": None}
    ficheros, casos, tck, money = [], 0, False, False
    for r, _, fs in os.walk(base):
        for fn in fs:
            if fn.endswith(('.test.ts', '.spec.ts')):
                p = os.path.join(r, fn)
                s = open(p, encoding='utf-8', errors='replace').read()
                ficheros.append(os.path.relpath(p, ARBOL))
                casos += len(RE_CASO.findall(s))
                if RE_TCK.search(s): tck = True
                if re.search(r'money[-_ ]?path', s, re.IGNORECASE): money = True
    return {"dir": os.path.relpath(base, ARBOL), "ficheros_de_test": len(ficheros),
            "casos_estaticos": casos, "invoca_TCK": tck, "nombra_money_path": money,
            "rutas": sorted(ficheros)[:6]}

tabla = []
for d in LOS_20:
    e = enlace.get(d)
    a = ensayos(d)
    book = (e or {}).get("Book", "")
    tabla.append({
      "adaptador": d,
      "EN_EL_FICHERO": e is not None,
      "tabla": (e or {}).get("tabla"),
      "nombre_de_pantalla": (e or {}).get("nombre_de_pantalla"),
      "BOOK": book,
      "BOOK_IMPLEMENTADA": bool(book) and not book.startswith("Pending"),
      "ENSAYO": a,
    })

ausentes   = [t["adaptador"] for t in tabla if not t["EN_EL_FICHERO"]]
implement  = [t["adaptador"] for t in tabla if t["BOOK_IMPLEMENTADA"]]
pendientes = [t["adaptador"] for t in tabla if t["EN_EL_FICHERO"] and not t["BOOK_IMPLEMENTADA"]]

# el cardinal que la 119 leyo, RE-MEDIDO con el mismo anclaje
celdas_tck_verified = len(re.findall(r'TCK verified', txt))
celdas_pending_book = len([t for t in f_stand if t[cab_stand.index("Book")].startswith("Pending")])

out = {
 "AVISO": "CERO TESTS EJECUTADOS. Todo recuento de casos es ESTATICO.",
 "repositorio": "TelivityAI/otaip",
 "HEAD": open(os.path.join(ARBOL, ".git/HEAD")).read().strip() if os.path.exists(os.path.join(ARBOL, ".git/HEAD")) else None,
 "HEAD_de_la_119": cob["HEAD"],
 "CONTROLES": CONTROLES,
 "COTA_120_P2": {
   "enunciado": ">= 15 de los 20 con `Book` IMPLEMENTADA (no Pending)",
   "medido": len(implement), "pendientes": pendientes,
   "VEREDICTO": "ACIERTO" if len(implement) >= 15 else "REFUTADA",
 },
 "COTA_120_P2a": {
   "enunciado": ">= 1 de los 20 AUSENTE del fichero",
   "medido": len(ausentes), "quienes": ausentes,
   "VEREDICTO": "ACIERTO" if len(ausentes) >= 1 else "REFUTADA",
   "por_que": ("la 119 leyo 12 `TCK verified` + 2 `Pending` = 14 celdas y de ahi se "
               "infirio cobertura parcial; el fichero tiene DOS tablas de adaptador "
               "(%d standalone + %d connect = %d) y las 14 celdas eran de UNA COLUMNA, "
               "no del catalogo" % (len(f_stand), len(f_conn), len(f_stand)+len(f_conn))),
 },
 "re_medida_de_los_cardinales_de_la_119": {
   "ocurrencias_de_TCK_verified": celdas_tck_verified,
   "celdas_Book_Pending_en_standalone": celdas_pending_book,
 },
 "TABLA_adaptador_x_capacidad_x_ensayo": tabla,
 "los_7_con_money_path_propio": LOS_7,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
