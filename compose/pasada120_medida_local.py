#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida local -- pasada 120 (travel). CERO RED.

Obligaciones aplicadas: 116 (re-derivar todo denominador aqui, no heredarlo),
133 (denominadores al sellar), 140 (control del operador en los DOS sentidos ANTES
de usar el valor), 143 (todo operador de recuento se ancla en la ETIQUETA SEMANTICA
de lo que cuenta, nunca en su MARCA tipografica).

108-D2: instrumento PROPIO. El de la 119 se LEYO, no se ejecuto.
116-D4: `Patr[oa]n` no casa `Patron` acentuado en clase POSIX => `Patr.{0,4}n`.
115-D3: todo recuento de slugs se deduplica POR NOMBRE, nunca por ruta.
116-D9: las cabeceras se LOCALIZAN ancladas a linea; la subcadena miente.
118-D3: ninguna familia por SUBCADENA; limite de palabra + control negativo.
118-D7: un slug en BLOQUE DE CODIGO o en PROSA no es un dato; solo FILAS DE TABLA.

Lo que anade esta pasada (CERO RED), al servicio de las nominaciones de la 119:
  1. nominacion 1: el CENSO DE AFIRMACIONES DE AUSENCIA publicadas -- cuantas frases
     del tipo «ausente en N rutas» existen, que N usan, y sobre cuantos slugs. Este es
     el DENOMINADOR que `120-P1` va a sondear con `ls-remote`; se mide ANTES de sellar
     para que la cota se selle sobre un numero conocido y el resultado sea el desconocido.
  2. nominacion 2: los 20 adaptadores de `otaip` SIN money-path propio, releidos del
     ARTEFACTO `pasada119_cobertura_v2.json` y SELLADOS aqui por nombre -- la 119 solo
     publico su cardinal.
  3. nominacion 3: los 8 hermanos de la 119 releidos del ARTEFACTO, con el REPARTO DE
     HOMONIMOS *deliberadamente NO agregado* (ver AVISO_P3): el umbral se sella en el
     sobre y se puntua en `pasada120_umbral.py`, no aqui.
  4. el puntero regional contra `git show HEAD`, y la serie de ruido anclada a etiqueta.
"""
import re, json, os, subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

RE_SLUG   = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'Patr.{0,4}n\s+(\d+)')
RE_OBLIG  = re.compile(r'obligaci.{0,4}n(?:es)?\s+(\d+)', re.IGNORECASE)
RE_RUIDO_ETIQUETA = re.compile(r'Serie de ruido\s+\*{0,2}#(\d+)')
RE_RUIDO_MARCA    = re.compile(r'(?<![\w#])#(\d{1,4})(?![\w])')

def norm(o, r):
    r = r.rstrip('.')
    if r.lower().endswith('.git'): r = r[:-4]
    return f"{o}/{r}"

textos = {f: open(os.path.join(RAIZ, f), encoding='utf-8').read() for f in FICHEROS}
todo = "\n".join(textos.values())

# ---------- 1. denominadores de corpus ----------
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
obligs   = sorted({int(x) for x in RE_OBLIG.findall(todo)})
ctrl_pat_pos = RE_PATRON.findall("=> `Patron 219` y Patron 143")
ctrl_pat_neg = RE_PATRON.findall("Patron de diseno sin numero; Patrones varios")

# ---------- 2. serie de ruido, obligacion 143 ----------
etiq  = sorted({int(x) for x in RE_RUIDO_ETIQUETA.findall(todo)})
marca = sorted({int(x) for x in RE_RUIDO_MARCA.findall(todo)})
excedente = [n for n in marca if n not in set(etiq)]
ctrl_ruido_pos = RE_RUIDO_ETIQUETA.findall("**Serie de ruido #59**. El id NO se lee del campo")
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
PUNTERO_PUBLICADO_POR_LA_119 = {"North America": 562, "EMEA": 4544, "APAC": 9472,
                                "LATAM": 13892, "Posicionamiento Globant": 18783}
subcadena_emea = len(re.findall(r'### EMEA', mkt))
cab_emea_ancladas = len([1 for l in mkt.splitlines() if re.match(r'^### EMEA\s*$', l)])

# ---------- 4. NOMINACION 1: el censo de AFIRMACIONES DE AUSENCIA publicadas ----------
# obligacion 143: se ancla en la ETIQUETA SEMANTICA («ausente/ausencia ... N rutas»),
# no en la marca tipografica de un numero suelto.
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
# controles en los DOS sentidos (obligacion 140), ANTES de usar el recuento
ctrl_aus_pos = bool(RE_AUSENCIA_RUTAS.search("61 de 65 sin ningun fichero en 62 rutas"))
ctrl_aus_pos2 = bool(RE_AUSENCIA_RUTAS.search("se publica como «ausente en 10 rutas», nunca"))
ctrl_aus_neg = bool(RE_AUSENCIA_RUTAS.search("el planificador calcula 62 rutas multimodales"))

# el denominador que `120-P1` va a sondear: el censo de la 117, releido del ARTEFACTO
cen = json.load(open(os.path.join(RAIZ, "compose/pasada117_p1_resultado.json"), encoding='utf-8'))
censo65 = [f["slug"] for f in cen["filas"]]
a_resondear56 = sorted([f["slug"] for f in cen["filas"] if not f.get("RECUPERA")])

# ---------- 5. NOMINACION 2: los 20 de `otaip`, SELLADOS POR NOMBRE ----------
cob = json.load(open(os.path.join(RAIZ, "compose/pasada119_cobertura_v2.json"), encoding='utf-8'))
LOS_20_SIN_MONEY_PATH = sorted(cob["adaptadores_que_LLAMAN_AL_TCK"]["quienes"])
LOS_7_CON_MONEY_PATH  = sorted(cob["adaptadores_con_ensayo_money_path_PROPIO"]["quienes"])
LOS_27 = sorted(cob["union_cubierto_por_money_path_o_TCK"]["quienes"])
coherencia_20 = (len(LOS_20_SIN_MONEY_PATH) == 20 and len(LOS_7_CON_MONEY_PATH) == 7
                 and len(LOS_27) == 27
                 and set(LOS_20_SIN_MONEY_PATH).isdisjoint(set(LOS_7_CON_MONEY_PATH)))

# ---------- 6. NOMINACION 3: los 8 hermanos, SIN agregar el reparto ----------
her = json.load(open(os.path.join(RAIZ, "compose/pasada119_hermanos.json"), encoding='utf-8'))
LOS_8 = [d["slug_del_censo"] for d in her["detalle_de_los_8"]]
AVISO_P3 = ("El reparto de homonimos de los 8 NO se agrega en este instrumento A PROPOSITO: "
            "`120-P3` sella un umbral sobre ese reparto y una cota sobre un numero que ya "
            "esta en mi pantalla no es una cota (regla de la 118). Solo se declara lo que YA "
            "estaba a la vista al abrir el artefacto: la PRIMERA fila "
            "(`0chu0/Triply-travel-planner`, 5 homonimos, 1 concede). Se puntua en "
            "`compose/pasada120_umbral.py`, DESPUES del commit del sobre.")
fila1_ya_vista = {"slug": her["detalle_de_los_8"][0]["slug_del_censo"],
                  "homonimos": her["detalle_de_los_8"][0]["hermanos_mismo_nombre_otro_dueno"],
                  "conceden": her["detalle_de_los_8"][0]["HERMANOS_QUE_CONCEDEN"]}

# ---------- 7. huella previa de los objetivos de la 120 ----------
OBJETIVOS = ["TelivityAI/otaip", "ADAPTER_STATUS", "referrer", "referral", "ls-remote"]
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
 "pasada": 120,
 "slugs_distintos": len(todos),
 "slugs_distintos_minuscula": len(minus),
 "difieren_solo_en_caja": len(todos) - len(minus),
 "filas_de_tabla_que_citan_slug": filas_con_slug,
 "por_fichero": {k: len(v) for k, v in por_fichero.items()},
 "lineas_por_fichero": lineas_por_fichero,
 "patron_maximo": patrones[-1], "patron_siguiente": patrones[-1] + 1,
 "patrones_distintos": len(patrones),
 "control_patron_positivo_espera_[219,143]": ctrl_pat_pos,
 "control_patron_negativo_espera_vacio": ctrl_pat_neg,
 "obligacion_maxima": obligs[-1], "obligacion_siguiente": obligs[-1] + 1,
 "SERIE_DE_RUIDO": {
   "operador": "Serie de ruido\\s+\\*{0,2}#(\\d+) -- ANCLADO EN LA ETIQUETA (obligacion 143)",
   "control_positivo_espera_59": ctrl_ruido_pos,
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
   "PUNTERO_PUBLICADO_POR_LA_119": PUNTERO_PUBLICADO_POR_LA_119,
   "PUNTERO_EN_HEAD": PUNTERO_EN_HEAD,
   "PUNTERO_EN_EL_CLON": PUNTERO_EN_CLON,
   "desfase_119_vs_HEAD": {k: PUNTERO_EN_HEAD.get(k, -1) - v
                           for k, v in PUNTERO_PUBLICADO_POR_LA_119.items()},
   "control_116_D9_subcadena_###_EMEA": subcadena_emea,
   "cabeceras_###_EMEA_ancladas_a_linea": cab_emea_ancladas,
 },
 "NOMINACION_1_censo_de_AFIRMACIONES_DE_AUSENCIA": {
   "control_positivo_1_espera_True": ctrl_aus_pos,
   "control_positivo_2_espera_True": ctrl_aus_pos2,
   "control_negativo_espera_False": ctrl_aus_neg,
   "afirmaciones_publicadas": len(afirmaciones),
   "valores_de_N_usados_con_etiqueta": dict(sorted(N_usados.items())),
   "marca_tipografica_N_rutas_sin_etiqueta": dict(sorted(n_rutas_sueltos.items())),
   "EXCEDENTE_DE_LA_MARCA": sum(n_rutas_sueltos.values()) - len(afirmaciones),
   "detalle": afirmaciones,
   "denominador_a_sondear_por_120_P1": len(a_resondear56),
   "censo_117_completo": len(censo65),
 },
 "NOMINACION_2_los_20_de_otaip_SELLADOS": {
   "coherencia_del_artefacto_7_mas_20_igual_27_y_disjuntos": coherencia_20,
   "LOS_20_SIN_MONEY_PATH_PROPIO": LOS_20_SIN_MONEY_PATH,
   "los_7_con_money_path_propio": LOS_7_CON_MONEY_PATH,
   "HEAD_del_clon_de_la_119": cob["HEAD"],
 },
 "NOMINACION_3_los_8_hermanos": {
   "AVISO_P3": AVISO_P3,
   "los_8_slugs": LOS_8,
   "unica_fila_ya_vista_al_abrir_el_artefacto": fila1_ya_vista,
 },
 "huella_previa_de_los_objetivos": presencia,
 "lineas_de_prepend_MEDIDAS": prepend,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
