#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida local -- pasada 119 (travel). CERO RED.

Obligaciones aplicadas: 116 (re-derivar todo denominador aqui, no heredarlo),
133 (denominadores al sellar), 140 (control del operador en los DOS sentidos ANTES
de usar el valor), 143 (todo operador de recuento se ancla en la ETIQUETA SEMANTICA
de lo que cuenta, nunca en su MARCA tipografica).

108-D2: instrumento PROPIO. Se LEYO el de la 118, no se ejecuto.
116-D4: `Patr[oa]n` no casa `Patron` acentuado en clase POSIX => `Patr.{0,4}n`.
115-D3: todo recuento de slugs se deduplica POR NOMBRE, nunca por ruta.
116-D9: las cabeceras se LOCALIZAN ancladas a linea; la subcadena miente.
118-D3: ninguna familia se detecta por SUBCADENA (`MIT` vive dentro de `transmit`,
        `limited` y `permitted`): todo detector de familia va anclado por limite de
        palabra, y ademas se publica su control negativo.
118-D5: esta medida NO decide si un fichero es append-only; eso lo decide el flujo
        de ESTA pasada, no el de la anterior.
118-D7: un slug en BLOQUE DE CODIGO o en PROSA no es un dato; solo cuentan FILAS DE TABLA.

Lo que anade esta pasada (CERO RED):
  1. el censo de 65 ausencias de la 117, releido del artefacto, listo para re-sondeo (nominacion 3);
  2. el cardinal del estrato `wallet` (nominacion 6), medido en vez de declarado por octava vez;
  3. la huella previa de los objetivos de la 119 en los ocho ficheros;
  4. el control de la lista CERRADA de familias contra las dos concesiones que ya la rompieron
     (`117-D4` licencia a medida, `118-D4` CC0), ANTES de proponer la lista abierta (nominacion 4).
"""
import re, json, os, subprocess

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

RE_SLUG   = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'Patr.{0,4}n\s+(\d+)')
RE_OBLIG  = re.compile(r'obligaci.{0,4}n(?:es)?\s+(\d+)', re.IGNORECASE)
RE_RUIDO_ETIQUETA = re.compile(r'Serie de ruido\s+#(\d+)')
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
ctrl_pat_pos = RE_PATRON.findall("=> `Patron 215` y Patron 143")
ctrl_pat_neg = RE_PATRON.findall("Patron de diseno sin numero; Patrones varios")

# ---------- 2. serie de ruido, obligacion 143 ----------
etiq  = sorted({int(x) for x in RE_RUIDO_ETIQUETA.findall(todo)})
marca = sorted({int(x) for x in RE_RUIDO_MARCA.findall(todo)})
excedente = [n for n in marca if n not in set(etiq)]
ctrl_ruido_pos = RE_RUIDO_ETIQUETA.findall("**Serie de ruido #58**. El id NO se lee del campo")
ctrl_ruido_neg = RE_RUIDO_ETIQUETA.findall("issue #1758, NAIC #632 y la numeracion #238 abandonada")
CAMPO_FLOTA_TRAVEL = 23   # rotation.json de la flota, LEIDO, nunca usado como fuente
sig = max(max(etiq), CAMPO_FLOTA_TRAVEL) + 1
apariciones_sig = len(re.findall(r'Serie de ruido\s+#%d\b' % sig, todo))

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
PUNTERO_PUBLICADO_POR_LA_118 = {"North America": 562, "EMEA": 4515, "APAC": 9412,
                                "LATAM": 13806, "Posicionamiento Globant": 18666}
subcadena_emea = len(re.findall(r'### EMEA', mkt))
cab_emea_ancladas = len([1 for l in mkt.splitlines() if re.match(r'^### EMEA\s*$', l)])

# ---------- 4. nominacion 3: el censo de 65 ausencias, releido del ARTEFACTO ----------
cen = json.load(open(os.path.join(RAIZ, "compose/pasada117_p1_resultado.json"), encoding='utf-8'))
filas65 = cen["filas"]
censo = [f["slug"] for f in filas65]
recuperaron_en_la_117 = sorted([f["slug"] for f in filas65 if f.get("RECUPERA")])
sin_ningun_fichero = sorted([f["slug"] for f in filas65 if not f.get("ficheros")])
# el conjunto a re-sondear: los que la 117 dejo SIN concesion
a_resondear = sorted([f["slug"] for f in filas65 if not f.get("RECUPERA")])
# los duenos, para la segunda mitad de la nominacion 3 (hermano bajo OTRA organizacion)
nombres_de_repo = {}
for s in censo:
    o, r = s.split('/', 1)
    nombres_de_repo.setdefault(r.lower(), []).append(s)
colisiones_de_nombre = {k: v for k, v in nombres_de_repo.items() if len(v) > 1}

# ---------- 5. nominacion 6: el estrato `wallet`, MEDIDO ----------
# obligacion 143: se cuenta la ETIQUETA (el slug en fila de tabla), no la palabra suelta.
RE_WALLET = re.compile(r'\bwallet\b', re.IGNORECASE)
wallet_filas, wallet_slugs = [], set()
for f, txt in textos.items():
    for i, l in enumerate(txt.splitlines(), 1):
        if l.lstrip().startswith('|') and RE_WALLET.search(l):
            sl = {norm(o, r) for o, r in RE_SLUG.findall(l)}
            wallet_slugs |= sl
            wallet_filas.append({"fichero": f, "linea": i, "slugs": sorted(sl)})
ctrl_wallet_pos = bool(RE_WALLET.search("| eudi-wallet | Apache-2.0 |"))
ctrl_wallet_neg = bool(RE_WALLET.search("| walletsomething | no es la palabra |".replace("wallet", "walletx")))

# ---------- 6. nominacion 4: la lista CERRADA de familias, contra lo que ya la rompio ----------
# 118-D3: anclaje por limite de palabra, nunca subcadena.
FAMILIAS = ["MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "GPL-3.0", "GPL-2.0",
            "LGPL-3.0", "AGPL-3.0", "MPL-2.0", "ISC", "Unlicense", "CC-BY-4.0",
            "CC-BY-3.0", "EPL-2.0", "OSL-3.0", "AFL-3.0"]
def familia_cerrada(texto):
    for fam in FAMILIAS:
        if re.search(r'(?<![\w-])' + re.escape(fam) + r'(?![\w-])', texto):
            return fam
    return None
CASOS = {
  "117-D4 licencia a medida": "Permission is hereby granted to the Client for internal use only.",
  "118-D4 CC0":               "y8y has waived all copyright and related or neighboring rights.",
  "control + MIT real":       "MIT License\n\nPermission is hereby granted, free of charge",
  "control - transmit":       "You may transmit limited copies as permitted herein.",
}
cerrada = {k: familia_cerrada(v) for k, v in CASOS.items()}

# ---------- 7. huella previa de los objetivos de la 119 ----------
OBJETIVOS = ["TelivityAI/otaip", "yealexchen/flyai", "alibaba-flyai/flyai-skill",
             "Ospivia", "danatoku/travelcrm-suite"]
presencia = {o: {f: len(re.findall(re.escape(o), txt))
                 for f, txt in textos.items() if re.search(re.escape(o), txt)}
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
 "fecha_de_la_117_y_la_118": "ambas 2026-12-29: la 119 COMPARTE FECHA con la 118 y se dice",
 "slugs_distintos": len(todos),
 "slugs_distintos_minuscula": len(minus),
 "difieren_solo_en_caja": len(todos) - len(minus),
 "filas_de_tabla_que_citan_slug": filas_con_slug,
 "por_fichero": {k: len(v) for k, v in por_fichero.items()},
 "lineas_por_fichero": lineas_por_fichero,
 "patron_maximo": patrones[-1], "patron_siguiente": patrones[-1] + 1,
 "patrones_distintos": len(patrones),
 "control_patron_positivo_espera_[215,143]": ctrl_pat_pos,
 "control_patron_negativo_espera_vacio": ctrl_pat_neg,
 "obligacion_maxima": obligs[-1], "obligacion_siguiente": obligs[-1] + 1,
 "SERIE_DE_RUIDO": {
   "operador": "Serie de ruido\\s+#(\\d+) -- ANCLADO EN LA ETIQUETA (obligacion 143)",
   "control_positivo_espera_58": ctrl_ruido_pos,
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
   "PUNTERO_PUBLICADO_POR_LA_118": PUNTERO_PUBLICADO_POR_LA_118,
   "PUNTERO_EN_HEAD": PUNTERO_EN_HEAD,
   "PUNTERO_EN_EL_CLON": PUNTERO_EN_CLON,
   "desfase_118_vs_HEAD": {k: PUNTERO_EN_HEAD.get(k, -1) - v
                           for k, v in PUNTERO_PUBLICADO_POR_LA_118.items()},
   "control_116_D9_subcadena_###_EMEA": subcadena_emea,
   "cabeceras_###_EMEA_ancladas_a_linea": cab_emea_ancladas,
 },
 "NOMINACION_3_censo_de_ausencias": {
   "denominador_del_censo": len(censo),
   "recuperaron_en_la_117": len(recuperaron_en_la_117),
   "slugs_que_recuperaron_en_la_117": recuperaron_en_la_117,
   "A_RESONDEAR": len(a_resondear),
   "sin_ningun_fichero_en_62_rutas": len(sin_ningun_fichero),
   "colisiones_de_nombre_de_repo_dentro_del_censo": colisiones_de_nombre,
   "primeros_10_a_resondear": a_resondear[:10],
 },
 "NOMINACION_6_estrato_wallet_MEDIDO": {
   "control_positivo": ctrl_wallet_pos, "control_negativo_espera_False": ctrl_wallet_neg,
   "filas_de_tabla_que_dicen_wallet": len(wallet_filas),
   "slugs_distintos_en_esas_filas": len(wallet_slugs),
   "slugs": sorted(wallet_slugs),
   "detalle": wallet_filas,
 },
 "NOMINACION_4_lista_cerrada_contra_lo_que_ya_la_rompio": cerrada,
 "huella_previa_de_los_objetivos": presencia,
 "lineas_de_prepend_MEDIDAS": prepend,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
