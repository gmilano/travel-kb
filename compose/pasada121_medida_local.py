#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida local -- pasada 121 (travel). CERO RED.

Obligaciones aplicadas: 116 (re-derivar todo denominador AQUI, no heredarlo), 133
(denominadores al sellar), 140 (control del operador en los DOS sentidos ANTES de usar
el valor), 143 (todo operador de recuento se ancla en la ETIQUETA SEMANTICA, nunca en
la MARCA tipografica).

108-D2: instrumento PROPIO. El de la 120 se LEYO, no se ejecuto.
116-D4: `Patr[oa]n` no casa `Patron` acentuado en clase POSIX => `Patr.{0,4}n`.
115-D3: todo recuento de slugs se deduplica POR NOMBRE, nunca por ruta.
116-D9: las cabeceras se LOCALIZAN ancladas a linea; la subcadena miente.
118-D7: un slug en BLOQUE DE CODIGO o en PROSA no es un dato; solo FILAS DE TABLA.

Lo que anade esta pasada (CERO RED), al servicio de las nominaciones de la 120:

  1. nominacion 1 (`Patron 220` al corpus): re-deriva el censo de AFIRMACIONES DE
     AUSENCIA con operador anclado a etiqueta, y -- esto es lo nuevo -- RECONSTRUYE
     QUE RUTAS SONDEO REALMENTE la 117 leyendo su instrumento, para saber si las 62
     rutas eran 31 nombres x 2 RAMAS (inflacion sin ceguera) o 62 nombres en UNA rama
     (inflacion CON ceguera). La diferencia decide si `121-P1a` puede sellarse en 0.
  2. nominacion 2 (censo de DECLARACION SIN CONCESION): fija el ESTRATO por nombre y
     cardinal -- los 56 del censo de ausencias -- y sella que ninguno de los 56 tiene
     hoy fichero de concesion segun el ARTEFACTO, que es lo que hace medible la
     pregunta «declara pero no concede».
  3. nominacion 5 (canal de manifiesto): releido del ARTEFACTO de la 117, cuantos de
     los 56 tenian manifiesto y cuantos produjeron familia. Es la TASA BASE que la
     120 dijo que habia que medir.
  4. el puntero regional contra `git show HEAD`, y la serie de ruido anclada a etiqueta.
"""
import re, json, os, subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

RE_SLUG   = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'Patr.{0,4}n\s+(\d+)')
RE_RECETA = re.compile(r'Receta\s+P(\d+)-(\d+)')
RE_OBLIG  = re.compile(r'obligaci.{0,4}n(?:es)?\s+(\d+)', re.IGNORECASE)
RE_RUIDO_ETIQUETA = re.compile(r'Serie de ruido\s+\*{0,2}#(\d+)')
RE_RUIDO_MARCA    = re.compile(r'(?<![\w#])#(\d{1,4})(?![\w])')

def norm(o, r):
    r = r.rstrip('.')
    if r.lower().endswith('.git'): r = r[:-4]
    return f"{o}/{r}"

textos = {f: open(os.path.join(RAIZ, f), encoding='utf-8').read() for f in FICHEROS}
todo = "\n".join(textos.values())

# ---------- 1. denominadores de corpus, RE-DERIVADOS ----------
por_fichero, todos, filas_con_slug = {}, set(), 0
for f, txt in textos.items():
    s = {norm(o, r) for o, r in RE_SLUG.findall(txt)}
    por_fichero[f] = s
    todos |= s
    for l in txt.splitlines():
        if l.lstrip().startswith('|') and RE_SLUG.search(l):
            filas_con_slug += 1
minus = {s.lower() for s in todos}

patrones = sorted({int(x) for x in RE_PATRON.findall(todo)})
recetas  = sorted({(int(a), int(b)) for a, b in RE_RECETA.findall(todo)})
obligs   = sorted({int(x) for x in RE_OBLIG.findall(todo)})
ctrl_pat_pos = RE_PATRON.findall("=> `Patron 223` y Patron 143")
ctrl_pat_neg = RE_PATRON.findall("Patron de diseno sin numero; Patrones varios")

# ---------- 2. serie de ruido, obligacion 143 ----------
etiq  = sorted({int(x) for x in RE_RUIDO_ETIQUETA.findall(todo)})
marca = sorted({int(x) for x in RE_RUIDO_MARCA.findall(todo)})
excedente = [n for n in marca if n not in set(etiq)]
ctrl_ruido_pos = RE_RUIDO_ETIQUETA.findall("**Serie de ruido #60**. El id NO se lee del campo")
ctrl_ruido_neg = RE_RUIDO_ETIQUETA.findall("issue #1758, NAIC #632 y la numeracion #238 abandonada")
CAMPO_FLOTA_TRAVEL = 23   # rotation.json de la flota, LEIDO, nunca usado como fuente
sig = max(max(etiq), CAMPO_FLOTA_TRAVEL) + 1
apariciones_sig = len(re.findall(r'Serie de ruido\s+\*{0,2}#%d\b' % sig, todo))

# ---------- 3. puntero regional de intel/market.md ----------
mkt = textos['intel/market.md']
def puntero(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        for r in ("North America", "EMEA", "APAC", "LATAM"):
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out
head_mkt = subprocess.run(["git", "-C", RAIZ, "show", "HEAD:intel/market.md"],
                          capture_output=True, text=True).stdout
PUNTERO_EN_HEAD = puntero(head_mkt)
PUNTERO_EN_CLON = puntero(mkt)
PUNTERO_PUBLICADO_POR_LA_120 = {"North America": 562, "EMEA": 4572, "APAC": 9539,
                                "LATAM": 13989, "Posicionamiento Globant": 18917}
subcadena_emea = len(re.findall(r'### EMEA', mkt))
cab_emea_ancladas = len([1 for l in mkt.splitlines() if re.match(r'^### EMEA\s*$', l)])

# ---------- 4. NOMINACION 1: censo de AFIRMACIONES DE AUSENCIA, re-derivado ----------
RE_AUSENCIA_RUTAS = re.compile(
    r'(?:ausen\w+|sin\s+(?:ning[uú]n\s+)?fichero\w*|no\s+hallad\w+)'
    r'[^.\n]{0,80}?\ben\s+\*{0,2}(\d{1,3})\*{0,2}\s+rutas', re.IGNORECASE)
RE_N_RUTAS_SUELTO = re.compile(r'\b(\d{1,3})\s+rutas\b', re.IGNORECASE)
afirmaciones, N_usados = [], {}
for f, txt in textos.items():
    for i, l in enumerate(txt.splitlines(), 1):
        for n in RE_AUSENCIA_RUTAS.findall(l):
            afirmaciones.append({"fichero": f, "linea": i, "N": int(n),
                                 "texto": l.strip()[:170]})
            N_usados[int(n)] = N_usados.get(int(n), 0) + 1
n_rutas_sueltos = {}
for n in RE_N_RUTAS_SUELTO.findall(todo):
    n_rutas_sueltos[int(n)] = n_rutas_sueltos.get(int(n), 0) + 1
ctrl_aus_pos  = bool(RE_AUSENCIA_RUTAS.search("61 de 65 sin ningun fichero en 62 rutas"))
ctrl_aus_pos2 = bool(RE_AUSENCIA_RUTAS.search("se publica como «ausente en 10 rutas», nunca"))
ctrl_aus_neg  = bool(RE_AUSENCIA_RUTAS.search("el planificador calcula 62 rutas multimodales"))
TODAS_PARES = all(n % 2 == 0 for n in N_usados)

# ---------- 4b. LO NUEVO: que rutas sondeo REALMENTE la 117 ----------
# Se lee el INSTRUMENTO de la 117, no su prosa. Decide si «62 rutas» era
# 31 nombres x 2 ramas (inflacion SIN ceguera) o 62 nombres en UNA rama (CON ceguera).
src117 = open(os.path.join(RAIZ, "compose/pasada117_p1_resultado.json"), encoding='utf-8')
cen = json.load(src117)
censo65    = [f["slug"] for f in cen["filas"]]
a_resondear56 = sorted([f["slug"] for f in cen["filas"] if not f.get("RECUPERA")])
RUTAS_POR_SLUG_117 = cen.get("rutas_por_slug")
# reconstruccion de la rejilla desde el propio artefacto de la 117
rutas_vistas = set()
for fila in cen["filas"]:
    for fich in fila.get("ficheros", []):
        rutas_vistas.add(fich if isinstance(fich, str) else json.dumps(fich))
# ramas nombradas en las rutas efectivamente HALLADAS por la 117
ramas_en_rutas_halladas = {}
for r in rutas_vistas:
    for rama in ("main", "master"):
        if "/%s/" % rama in r:
            ramas_en_rutas_halladas[rama] = ramas_en_rutas_halladas.get(rama, 0) + 1

# ---------- 5. NOMINACION 2: el ESTRATO del censo de declaracion, FIJADO ----------
alias = json.load(open(os.path.join(RAIZ, "compose/pasada120_alias.json"), encoding='utf-8'))
RAMA_POR_SLUG = {d["slug"]: d["ramas"] for d in alias["filas"]}
MAIN_ONLY   = alias["MAIN_ONLY"]
MASTER_ONLY = alias["MASTER_ONLY"]
NI_UNA_NI_OTRA = alias["NI_MAIN_NI_MASTER"]
coherencia_56 = (len(MAIN_ONLY) + len(MASTER_ONLY) + len(alias["AMBAS"])
                 + len(NI_UNA_NI_OTRA) == 56
                 and sorted(RAMA_POR_SLUG) == a_resondear56)
# el estrato se declara POR NOMBRE y cardinal (regla de la 119: por nombre, no por cardinal)
ESTRATO_DECLARACION = a_resondear56
# sellado: segun el ARTEFACTO, ninguno de los 56 tiene fichero de concesion hallado
con_fichero_en_117 = [f["slug"] for f in cen["filas"]
                      if not f.get("RECUPERA") and f.get("ficheros")]

# ---------- 6. NOMINACION 5: tasa base del canal de manifiesto, del ARTEFACTO ----------
con_manifiesto_117 = [f["slug"] for f in cen["filas"]
                      if not f.get("RECUPERA") and f.get("manifiestos")]
manif_con_familia  = [f["slug"] for f in cen["filas"]
                      if not f.get("RECUPERA") and f.get("familias_por_MANIFIESTO")]

# ---------- 7. huella previa de los objetivos de la 121 ----------
OBJETIVOS = ["siteminder", "pmsXchange", "SiteConnect", "etalab/transport-profil-netex-fr",
             "flyai", "package.json", "ADAPTER_STATUS"]
presencia = {o: {f: len(re.findall(re.escape(o), txt, re.IGNORECASE))
                 for f, txt in textos.items() if re.search(re.escape(o), txt, re.IGNORECASE)}
             for o in OBJETIVOS}

# ---------- 8. lineas de prepend de los dos trending, MEDIDAS ----------
def primera_cab_fechada(txt):
    for i, l in enumerate(txt.splitlines(), 1):
        if re.match(r'^## \d{4}-\d{2}-\d{2}', l): return i
    return None
prepend = {f: primera_cab_fechada(textos[f]) for f in ("agents/trending.md", "repos/trending.md")}
lineas_por_fichero = {f: len(txt.splitlines()) for f, txt in textos.items()}

out = {
 "CERO_RED": True,
 "pasada": 121,
 "slugs_distintos": len(todos),
 "slugs_distintos_minuscula": len(minus),
 "difieren_solo_en_caja": len(todos) - len(minus),
 "filas_de_tabla_que_citan_slug": filas_con_slug,
 "por_fichero": {k: len(v) for k, v in por_fichero.items()},
 "lineas_por_fichero": lineas_por_fichero,
 "patron_maximo": patrones[-1], "patron_siguiente": patrones[-1] + 1,
 "patrones_distintos": len(patrones),
 "receta_maxima": "P%d-%d" % recetas[-1], "recetas_distintas": len(recetas),
 "control_patron_positivo_espera_[223,143]": ctrl_pat_pos,
 "control_patron_negativo_espera_vacio": ctrl_pat_neg,
 "obligacion_maxima": obligs[-1], "obligacion_siguiente": obligs[-1] + 1,
 "SERIE_DE_RUIDO": {
   "operador": "Serie de ruido\\s+\\*{0,2}#(\\d+) -- ANCLADO EN LA ETIQUETA (obligacion 143)",
   "control_positivo_espera_60": ctrl_ruido_pos,
   "control_negativo_espera_vacio": ctrl_ruido_neg,
   "lecturas_etiquetadas": len(etiq), "maximo_etiquetado": max(etiq), "serie": etiq,
   "huecos": [n for n in range(min(etiq), max(etiq)) if n not in set(etiq)],
   "campo_flota_travel": CAMPO_FLOTA_TRAVEL,
   "ids_por_encima_del_campo_de_flota": max(etiq) - CAMPO_FLOTA_TRAVEL,
   "ID_DE_ESTA_PASADA": sig,
   "regla": "max(campo_flota, maximo ETIQUETADO leido en los ficheros) + 1",
   "apariciones_previas_del_id_debe_ser_0": apariciones_sig,
   "operador_de_MARCA_maximo": max(marca),
   "CARDINAL_DEL_EXCEDENTE_DE_LA_MARCA": len(excedente),
 },
 "MARKET": {
   "PUNTERO_PUBLICADO_POR_LA_120": PUNTERO_PUBLICADO_POR_LA_120,
   "PUNTERO_EN_HEAD": PUNTERO_EN_HEAD,
   "PUNTERO_EN_EL_CLON": PUNTERO_EN_CLON,
   "desfase_120_vs_HEAD": {k: PUNTERO_EN_HEAD.get(k, -1) - v
                           for k, v in PUNTERO_PUBLICADO_POR_LA_120.items()},
   "control_116_D9_subcadena_###_EMEA": subcadena_emea,
   "cabeceras_###_EMEA_ancladas_a_linea": cab_emea_ancladas,
 },
 "NOMINACION_1_censo_de_AFIRMACIONES_DE_AUSENCIA": {
   "control_positivo_1_espera_True": ctrl_aus_pos,
   "control_positivo_2_espera_True": ctrl_aus_pos2,
   "control_negativo_espera_False": ctrl_aus_neg,
   "afirmaciones_publicadas": len(afirmaciones),
   "valores_de_N_usados_con_etiqueta": dict(sorted(N_usados.items())),
   "TODAS_LAS_N_SON_PARES": TODAS_PARES,
   "marca_tipografica_N_rutas_sin_etiqueta": dict(sorted(n_rutas_sueltos.items())),
   "EXCEDENTE_DE_LA_MARCA": sum(n_rutas_sueltos.values()) - len(afirmaciones),
   "detalle": afirmaciones,
   "RUTAS_POR_SLUG_DECLARADO_POR_LA_117": RUTAS_POR_SLUG_117,
   "rutas_halladas_distintas_en_el_artefacto_117": len(rutas_vistas),
   "ramas_nombradas_en_las_rutas_HALLADAS": ramas_en_rutas_halladas,
   "denominador_a_sondear_por_121_P1": len(a_resondear56),
   "censo_117_completo": len(censo65),
 },
 "NOMINACION_2_ESTRATO_de_declaracion_SIN_concesion": {
   "coherencia_56_y_ramas_cuadran_con_el_censo": coherencia_56,
   "ESTRATO_nombrado": "los 56 del censo de ausencias de la 117 (artefacto pasada117_p1_resultado.json)",
   "cardinal_del_estrato": len(ESTRATO_DECLARACION),
   "de_los_56_con_ALGUN_fichero_hallado_en_117": len(con_fichero_en_117),
   "quienes_con_fichero": con_fichero_en_117,
   "reparto_de_rama": {"MAIN_ONLY": len(MAIN_ONLY), "MASTER_ONLY": len(MASTER_ONLY),
                       "NI_MAIN_NI_MASTER": NI_UNA_NI_OTRA},
 },
 "NOMINACION_5_tasa_base_del_canal_de_manifiesto": {
   "de_los_56_con_manifiesto_hallado": len(con_manifiesto_117),
   "quienes": con_manifiesto_117,
   "de_esos_los_que_produjeron_familia": len(manif_con_familia),
   "AVISO": ("la 120 dijo «11 de los 56 tenian manifiesto SIN campo license». Este "
             "instrumento RE-DERIVA la cifra del artefacto en vez de heredarla."),
 },
 "huella_previa_de_los_objetivos": presencia,
 "lineas_de_prepend_MEDIDAS": prepend,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
