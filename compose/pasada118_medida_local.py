#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida local -- pasada 118 (travel). CERO RED.

Obligaciones aplicadas: 116 (re-derivar todo denominador aqui, no heredarlo),
133 (denominadores al sellar), 140 (control del operador en los DOS sentidos ANTES
de usar el valor), 143 (todo operador de recuento se ancla en la ETIQUETA SEMANTICA
de lo que cuenta, nunca en su MARCA tipografica).

108-D2: instrumento PROPIO. Se LEYO el de la 117, no se ejecuto.
116-D4: `Patr[oá]n` no casa `Patrón` en clase POSIX => `Patr.{0,4}n`.
115-D3: todo recuento de slugs se deduplica POR NOMBRE, nunca por ruta.
116-D9 / 115-D8: las cabeceras se LOCALIZAN y se COMPRUEBAN con la MISMA regex
        anclada a linea; la subcadena `### EMEA` casa 17 veces donde la cabecera es 1.
117-D3: todo detector de familia corre sobre la CELDA que corresponde, no sobre la
        fila entera, porque la celda de descripcion contiene prosa que nombra licencias.

Lo que anade esta pasada, para la nominacion 3 de la 117 (CERO RED):
   localizar, con fichero y numero de linea, toda fila de tabla que cite uno de los
   OCHO slugs que `117-P1` corrigio y que SIGA declarando ausencia de concesion.
"""
import re, json, os, subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

RE_SLUG   = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'Patr.{0,4}n\s+(\d+)')
RE_OBLIG  = re.compile(r'obligaci.{0,4}n(?:es)?\s+(\d+)', re.IGNORECASE)
RE_RUIDO_ETIQUETA = re.compile(r'Serie de ruido\s+#(\d+)')          # obligacion 143: ETIQUETA
RE_RUIDO_MARCA    = re.compile(r'(?<![\w#])#(\d{1,4})(?![\w])')      # la MARCA, solo para el excedente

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
# control del operador de patrones, los dos sentidos, ANTES de usar el valor
ctrl_pat_pos = RE_PATRON.findall("=> `Patrón 212` y Patron 143")
ctrl_pat_neg = RE_PATRON.findall("Patron de diseno sin numero; Patrones varios")

# ---------- 2. serie de ruido, obligacion 143 ----------
etiq  = sorted({int(x) for x in RE_RUIDO_ETIQUETA.findall(todo)})
marca = sorted({int(x) for x in RE_RUIDO_MARCA.findall(todo)})
excedente = [n for n in marca if n not in set(etiq)]
ctrl_ruido_pos = RE_RUIDO_ETIQUETA.findall("**Serie de ruido #57**. 🔴 El id NO se lee del campo")
ctrl_ruido_neg = RE_RUIDO_ETIQUETA.findall("issue #1758, NAIC #632 y la numeracion #238 abandonada")
CAMPO_FLOTA_TRAVEL = 23          # rotation.json de la flota, leido, NO usado como fuente
sig = max(etiq) + 1
apariciones_sig = len(re.findall(r'Serie de ruido\s+#%d\b' % sig, todo))

# ---------- 3. cabeceras y puntero de intel/market.md ----------
mkt = textos['intel/market.md']
def cab_region(txt, r):
    return [i for i, l in enumerate(txt.splitlines(), 1)
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l)]
cab_opp = [i for i, l in enumerate(mkt.splitlines(), 1)
           if re.match(r'^## Opportunities by region\s*$', l)]
cab_reg = {r: cab_region(mkt, r) for r in ("North America", "EMEA", "APAC", "LATAM", "Global")}
subcadena_emea = len(re.findall(r'### EMEA', mkt))     # control de 116-D9: la subcadena miente
def puntero(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        for r in ("North America", "EMEA", "APAC", "LATAM"):
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out
head_mkt = subprocess.run(["git", "-C", RAIZ, "show", "HEAD:intel/market.md"],
                          capture_output=True, text=True).stdout
PUNTERO_EN_HEAD = puntero(head_mkt)          # 115-D7: contra HEAD, no contra mi fichero a medias
PUNTERO_EN_CLON = puntero(mkt)

# ---------- 4. nominacion 3 de la 117: las filas que SIGUEN mintiendo ----------
OCHO = {   # de compose/pasada117_p1_corregido.json, leido (ARTEFACTO, no red)
 "MobilityData/gbfs":              ("CC-BY-3.0", "master/LICENSE",        19467),
 "Y-66/Traveler":                  ("MIT",       "master/pyproject.toml",  1505),
 "amith-vp/indian-railway-mcp":    ("MIT",       "main/package.json",       888),
 "bgyuds72/haji-umroh":            ("MIT",       "main/license.txt",       1114),
 "iUltimateLP/ArduinoIBIS":        ("MIT",       "main/LICENSE",           1073),
 "llathrop/Dive_Service_Management":("MIT",      "master/pyproject.toml",  1343),
 "mgoberfield/GIFTs":              ("GPL-3.0",   "master/LICENSE.md",       711),
 "michaelpersonal/trip-optimizer": ("MIT",       "master/package.json",    1116),
}
# 117-D3: la ausencia se busca en la fila, pero se EXIGE que la fila sea de TABLA y
# se publica el texto completo para que la correccion se audite a ojo, no de palabra.
RE_AUSENCIA = re.compile(
    r'[Ss]in (?:ninguna )?concesi[oó]n|SIN concesi[oó]n|no resuelve a (?:ninguna )?familia|'
    r'NO IMPORTAR|sin licencia|SIN LICENCIA|ninguna concesi[oó]n', re.UNICODE)
RE_YA_CORREGIDA = re.compile(r'corregid[ao] pasada 11[78]|117-P1|118-P2')
stale = []
for f, txt in textos.items():
    for i, l in enumerate(txt.splitlines(), 1):
        if not l.lstrip().startswith('|'):
            continue
        slugs_en_fila = {norm(o, r) for o, r in RE_SLUG.findall(l)}
        hit = slugs_en_fila & set(OCHO)
        if hit and RE_AUSENCIA.search(l):
            stale.append({"fichero": f, "linea": i, "slugs": sorted(hit),
                          "ya_marcada_como_corregida": bool(RE_YA_CORREGIDA.search(l)),
                          "texto": l.strip()[:400]})
ficheros_afectados = sorted({x["fichero"] for x in stale})
# control del operador de ausencia, los DOS sentidos, antes de usar el recuento
ctrl_aus_pos = bool(RE_AUSENCIA.search("| [a/b](https://github.com/a/b) | SIN concesión en 52 rutas |"))
ctrl_aus_neg = bool(RE_AUSENCIA.search("| [a/b](https://github.com/a/b) | MIT leida de main/LICENSE |"))
# y el control que 117-D3 exige: una fila que NOMBRA la ausencia en su celda de DESCRIPCION
ctrl_aus_prosa = bool(RE_AUSENCIA.search("| x | MIT | aparece junto a repos sin licencia en toda busqueda |"))

# ---------- 5. presencia previa de los objetivos de esta pasada ----------
OBJETIVOS = ["TelivityAI/otaip", "felixsastre/typeb-reader", "felixsastre/typeb-reader-ex"]
presencia = {o: {f: len(re.findall(re.escape(o), txt)) for f, txt in textos.items() if re.search(re.escape(o), txt)}
             for o in OBJETIVOS}

# ---------- 6. lineas de prepend de los dos trending, MEDIDAS ----------
def primera_cab_fechada(txt):
    for i, l in enumerate(txt.splitlines(), 1):
        if re.match(r'^## \d{4}-\d{2}-\d{2}', l): return i
    return None
prepend = {f: primera_cab_fechada(textos[f]) for f in ("agents/trending.md", "repos/trending.md")}

# ---------- 7. familias no comerciales (continuidad con 117-P2) ----------
NC = ["PolyForm", "Prosperity", "BUSL", "Business Source", "Elastic License", "SSPL",
      "Commons Clause", "Fair Source", "Functional Source", "Source-Available", "CC-BY"]
menciones_nc = {k: len(re.findall(re.escape(k), todo)) for k in NC}

out = {
 "CERO_RED": True,
 "slugs_distintos": len(todos),
 "slugs_distintos_minuscula": len(minus),
 "difieren_solo_en_caja": len(todos) - len(minus),
 "filas_de_tabla_que_citan_slug": filas_con_slug,
 "por_fichero": {k: len(v) for k, v in por_fichero.items()},
 "patron_maximo": patrones[-1], "patron_siguiente": patrones[-1] + 1,
 "patrones_distintos": len(patrones),
 "control_patron_positivo_espera_[212,143]": ctrl_pat_pos,
 "control_patron_negativo_espera_vacio": ctrl_pat_neg,
 "obligacion_maxima": obligs[-1],
 "SERIE_DE_RUIDO": {
   "operador": "Serie de ruido\\s+#(\\d+)  -- ANCLADO EN LA ETIQUETA (obligacion 143)",
   "control_positivo_espera_57": ctrl_ruido_pos,
   "control_negativo_espera_vacio": ctrl_ruido_neg,
   "lecturas_etiquetadas": len(etiq), "maximo_etiquetado": max(etiq),
   "serie": etiq,
   "huecos": [n for n in range(min(etiq), max(etiq)) if n not in set(etiq)],
   "campo_flota_travel": CAMPO_FLOTA_TRAVEL,
   "ids_por_encima_del_campo_de_flota": max(etiq) - CAMPO_FLOTA_TRAVEL,
   "ID_DE_ESTA_PASADA": sig,
   "regla": "max(campo_flota, maximo ETIQUETADO leido en los ficheros) + 1",
   "apariciones_previas_del_id_debe_ser_0": apariciones_sig,
   "operador_de_MARCA_lecturas": len(marca),
   "operador_de_MARCA_maximo": max(marca),
   "CARDINAL_DEL_EXCEDENTE_DE_LA_MARCA": len(excedente),
 },
 "MARKET": {
   "cabecera_opportunities_lineas": cab_opp,
   "cabeceras_region_lineas": cab_reg,
   "control_116_D9_subcadena_###_EMEA": subcadena_emea,
   "PUNTERO_EN_HEAD": PUNTERO_EN_HEAD,
   "PUNTERO_EN_EL_CLON": PUNTERO_EN_CLON,
   "desfase_HEAD_vs_clon": {k: PUNTERO_EN_CLON.get(k, -1) - v for k, v in PUNTERO_EN_HEAD.items()},
 },
 "NOMINACION_3_filas_que_siguen_declarando_ausencia": {
   "control_operador_positivo": ctrl_aus_pos,
   "control_operador_negativo": ctrl_aus_neg,
   "control_117_D3_prosa_en_celda_de_descripcion_casa": ctrl_aus_prosa,
   "filas": len(stale),
   "ficheros_afectados": ficheros_afectados,
   "cardinal_de_ficheros_afectados": len(ficheros_afectados),
   "por_slug": {s: sum(1 for x in stale if s in x["slugs"]) for s in sorted(OCHO)},
   "detalle": stale,
 },
 "presencia_previa_de_los_objetivos": presencia,
 "lineas_de_prepend_MEDIDAS": prepend,
 "menciones_familias_no_comerciales": menciones_nc,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
