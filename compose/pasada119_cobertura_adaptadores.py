#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""119-P1 -- cobertura de test por adaptador, en TelivityAI/otaip. Lee un CLON LOCAL.

118-D1: no se adivina la ruta por el nombre. Los ficheros de test se ENUMERAN del arbol.
118-D3: ningun token se busca por SUBCADENA; todo va anclado por limite de palabra, y se
        publica el control negativo al lado.
140:    control del operador en los DOS sentidos ANTES de usar el recuento.
89-D1:  no se usa `grep -c ... || echo 0`; se cuenta en python.

Se distinguen DOS operadores, porque son preguntas distintas:
  (a) TEST PROPIO     -- existe un fichero de test DENTRO del directorio del adaptador;
  (b) NOMBRADO EN TEST-- el token del adaptador aparece en el CONTENIDO de algun fichero
                         de test, viva donde viva ese fichero.
Y un tercero, el que la cota pide:
  (c) NOMBRADO EN ENSAYO DEL CAMINO DEL DINERO -- idem, pero solo sobre los ficheros de
      test cuyo NOMBRE contiene `money-path` o `tck`.
"""
import os, re, json, sys

ARBOL = "/home/user/pw-otaip/otaip"
SELLO = json.load(open("/home/user/travel-kb/compose/pasada119_diez_sellados.json", encoding="utf-8"))
DIEZ = SELLO["LOS_DIEZ_SELLADOS"]["connect_8"] + SELLO["LOS_DIEZ_SELLADOS"]["standalone_2"]
VEINTISIETE = (SELLO["censo_de_directorios_SIN_ABRIR_TESTS"]["packages/adapters"]
               + SELLO["censo_de_directorios_SIN_ABRIR_TESTS"]["packages/connect/src/suppliers"])
DIECISIETE = SELLO["LOS_17_COMPLEMENTO_DERIVADOS_AQUI"]

# --- 1. enumerar los ficheros de test del arbol (118-D1: enumerar, no adivinar) ---
tests = []
for raiz, dirs, ficheros in os.walk(ARBOL):
    dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', 'dist', 'build')]
    for f in ficheros:
        if re.search(r'\.(test|spec)\.(ts|tsx|js|mjs)$', f) or '__tests__' in raiz:
            if f.endswith(('.ts', '.tsx', '.js', '.mjs')):
                tests.append(os.path.join(raiz, f))
tests = sorted(set(tests))
rel = lambda p: os.path.relpath(p, ARBOL)
cuerpos = {}
for p in tests:
    try:
        cuerpos[p] = open(p, encoding='utf-8', errors='replace').read()
    except OSError:
        cuerpos[p] = ""

money = [p for p in tests if re.search(r'money-path|money_path|tck', rel(p), re.IGNORECASE)]

def tok(nombre):
    """Token anclado por limite de palabra. `travelport` tambien casa `Travelport+`."""
    base = re.escape(nombre).replace(r'\-', r'[-_ ]?')
    return re.compile(r'(?<![A-Za-z0-9])' + base + r'(?![A-Za-z0-9])', re.IGNORECASE)

# --- control del operador, los DOS sentidos, ANTES de usar ningun recuento (140) ---
CTRL = {
 "positivo_sabre_en_una_cadena":   bool(tok("sabre").search("createAdapter({ supplier: 'sabre' })")),
 "positivo_travelport_con_mas":    bool(tok("travelport").search("Travelport+ NDC drill")),
 "positivo_guion_bajo_vs_guion":   bool(tok("expedia-rapid").search("expedia_rapid adapter")),
 "negativo_inventado":             bool(tok("zzqxinventado").search(" ".join(cuerpos.values())[:200000])),
 "negativo_subcadena_beds24_en_cloudbeds": bool(tok("beds24").search("cloudbeds adapter")),
 "negativo_subcadena_mews_en_palabra":     bool(tok("mews").search("the framework homewson")),
}
assert CTRL["positivo_sabre_en_una_cadena"] and CTRL["positivo_travelport_con_mas"], "control positivo CAIDO"
assert not CTRL["negativo_inventado"] and not CTRL["negativo_subcadena_beds24_en_cloudbeds"], "control negativo CAIDO"

# --- 2. las tres coberturas, por adaptador ---
filas = {}
for a in VEINTISIETE:
    t = tok(a)
    propios = [rel(p) for p in tests
               if re.search(r'(?:^|/)(?:packages/adapters/%s|suppliers/%s)/' % (re.escape(a), re.escape(a)), rel(p))]
    nombrado = [rel(p) for p in tests if t.search(cuerpos[p])]
    en_money = [rel(p) for p in money if t.search(cuerpos[p])]
    filas[a] = {
      "en_los_10_del_scorecard": a in DIEZ,
      "test_propio": len(propios), "ficheros_propios": propios[:6],
      "nombrado_en_test": len(nombrado),
      "nombrado_en_ensayo_camino_del_dinero": len(en_money),
      "ejemplos_money": en_money[:4],
    }

diez = {a: filas[a] for a in DIEZ}
diecisiete = {a: filas[a] for a in DIECISIETE}

p1_sin_ningun_test_que_los_nombre = sorted([a for a in DIECISIETE if filas[a]["nombrado_en_test"] == 0])
p1_sin_test_propio               = sorted([a for a in DIECISIETE if filas[a]["test_propio"] == 0])
p1a_diez_en_money                = sorted([a for a in DIEZ if filas[a]["nombrado_en_ensayo_camino_del_dinero"] > 0])
p1b_fuera_de_los_10_con_test     = sorted([a for a in DIECISIETE if filas[a]["test_propio"] > 0])

out = {
 "repositorio": "TelivityAI/otaip", "HEAD": SELLO["HEAD_del_clon"],
 "CONTROLES_DEL_OPERADOR": CTRL,
 "ficheros_de_test_enumerados": len(tests),
 "de_ellos_ensayos_del_camino_del_dinero_o_TCK": len(money),
 "lista_money": [rel(p) for p in money],
 "COTA_119_P1": {
   "enunciado": "de los 17, >= 12 no tendran NI UN test que los nombre",
   "sin_ningun_test_que_los_nombre": len(p1_sin_ningun_test_que_los_nombre),
   "quienes": p1_sin_ningun_test_que_los_nombre,
   "VEREDICTO": "ACIERTO" if len(p1_sin_ningun_test_que_los_nombre) >= 12 else "REFUTADA",
 },
 "COTA_119_P1a": {
   "enunciado": ">= 8 de los 10 del scorecard nombrados en ensayos del camino del dinero",
   "cuantos": len(p1a_diez_en_money), "quienes": p1a_diez_en_money,
   "los_que_NO": sorted(set(DIEZ) - set(p1a_diez_en_money)),
   "VEREDICTO": "ACIERTO" if len(p1a_diez_en_money) >= 8 else "REFUTADA",
 },
 "COTA_119_P1b": {
   "enunciado": "existira >= 1 adaptador fuera de los 10 que SI tiene test propio",
   "cuantos": len(p1b_fuera_de_los_10_con_test), "quienes": p1b_fuera_de_los_10_con_test,
   "VEREDICTO": "ACIERTO" if len(p1b_fuera_de_los_10_con_test) >= 1 else "REFUTADA",
 },
 "sin_test_propio_entre_los_17": {"cuantos": len(p1_sin_test_propio), "quienes": p1_sin_test_propio},
 "TABLA_adaptador_x_cobertura": filas,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
