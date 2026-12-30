#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""122-D5 (travel). CERO RED. Re-mide el estrato de 122-M3 CON ROL.

122-M3 ato cada token de familia a TODOS los slugs de la linea. Leyendo las lineas,
cuatro de los cinco "errores de la KB" que esta pasada estuvo a un paso de publicar
resultaron ser ESO: el token pertenecia a OTRO nombre de la misma linea.
  | motis-project/motis | MIT | ... La salida permisiva frente a OTP (LGPL) |
       -> `LGPL` es de OTP, y la CELDA de motis dice MIT.

Regla aplicada: en una fila de tabla, la licencia de un slug es la que esta en SU
CELDA (campo 2 o 3 del split por `|`), no la que aparece en cualquier parte de la fila.
Es la pregunta de `provenance89.sh` de retail -- "esta el valor EN la fila del slug?"--
aplicada a travel, donde nunca se habia hecho.
"""
import re, json, os, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OCHO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
FAM = r'\b(OSL-3\.0|AFL-3\.0|EPL-2\.0|EPL-1\.0|LGPL-3\.0|LGPL-2\.1|LGPL|EUPL-1\.2|EUPL|PolyForm[A-Za-z-]*|SSPL-1\.0|Zlib)\b'
TODAS = r'\b(MIT|Apache-2\.0|BSD-[23](?:-Clause)?|ISC|MPL-2\.0|AGPL-3\.0|GPL-3\.0|GPL-2\.0|LGPL-3\.0|LGPL-2\.1|LGPL|EUPL-1\.2|EUPL|OSL-3\.0|AFL-3\.0|EPL-2\.0|EPL-1\.0|PolyForm[A-Za-z-]*|SSPL-1\.0|Zlib|CC0|CC-BY[A-Z0-9.-]*|Unlicense|BUSL|Elastic|Prosperity)\b'
SLUG = r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?)/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?)'

est = json.load(open(os.path.join(RAIZ, "compose/pasada122_estrato.json")))["estrato"]
objetivo = set(est)

ev = collections.defaultdict(list)
for f in OCHO:
    for n, l in enumerate(open(os.path.join(RAIZ, f), encoding='utf-8'), 1):
        fams = set(re.findall(FAM, l))
        if not fams: continue
        slugs = ["%s/%s" % (o, r) for o, r in re.findall(SLUG, l)]
        if not slugs: continue
        dis = sorted(set(slugs))
        es_fila = l.lstrip().startswith("|")
        celda = None
        if es_fila:
            campos = [c.strip() for c in l.strip().strip('|').split('|')]
            # la celda del slug es la 1a; la licencia suele ser la 2a o la 3a
            for c in campos[1:4]:
                m = re.findall(TODAS, c)
                if m: celda = (c[:70], sorted(set(m))); break
        for s in dis:
            if s not in objetivo: continue
            ev[s].append({"fichero": f, "linea": n, "es_fila_de_tabla": es_fila,
                          "slugs_en_la_linea": len(dis),
                          "familias_de_la_clase_en_la_linea": sorted(fams),
                          "celda_de_licencia": celda})

limpio, ambiguo, contradice = {}, {}, {}
for s, evs in ev.items():
    afirm = set(est[s]["familias_afirmadas"])
    filas = [e for e in evs if e["es_fila_de_tabla"] and e["celda_de_licencia"]]
    multi = [e for e in evs if e["slugs_en_la_linea"] > 1]
    if filas:
        cel = set()
        for e in filas: cel |= set(e["celda_de_licencia"][1])
        # la celda CONTRADICE si no comparte ninguna familia con lo que 122-M3 le ato
        if cel and not (cel & afirm):
            contradice[s] = {"familias_que_122_M3_le_ato": sorted(afirm),
                             "lo_que_dice_SU_CELDA": sorted(cel),
                             "ejemplo": "%s:%d" % (filas[0]["fichero"], filas[0]["linea"]),
                             "celda": filas[0]["celda_de_licencia"][0]}
        else:
            limpio[s] = {"celda": sorted(cel), "atado": sorted(afirm)}
    elif multi:
        ambiguo[s] = {"atado": sorted(afirm), "lineas_con_varios_slugs": len(multi),
                      "ejemplo": "%s:%d" % (multi[0]["fichero"], multi[0]["linea"])}
    else:
        limpio[s] = {"celda": [], "atado": sorted(afirm), "solo_prosa_1_slug": True}

print(json.dumps({
 "CERO_RED": True, "instrumento": "122-D5 (re-medida CON ROL)",
 "denominador": len(est),
 "n_CONTRADICE_su_propia_celda": len(contradice),
 "n_ambiguo_prosa_multi_slug": len(ambiguo),
 "n_limpio": len(limpio),
 "CONTRADICE": contradice,
 "AMBIGUO": ambiguo,
}, ensure_ascii=False, indent=1))
