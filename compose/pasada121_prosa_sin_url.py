#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`121-M5` -- la clase que ningun operador de esta KB podia ver. CERO RED.

Hallazgo que la abre: `verticals/solutions.md:4944` recomienda
«Huly (Apache-2.0), Krayin (MIT), Apache OFBiz (Apache-2.0)» y **el fichero de concesion
de Huly es EPL-2.0**. Las tres estan nombradas EN PROSA, con la licencia PEGADA entre
parentesis, y **sin una sola URL de github**. El operador de corpus de esta KB exige
`github.com/owner/repo`, asi que estas afirmaciones de licencia **nunca entraron en
ningun denominador y ninguna de las 121 pasadas las verifico**.

Este instrumento mide el TAMANO de la clase: nombre propio + licencia entre parentesis,
en una linea SIN URL de github.
Obligacion 140: controles en los dos sentidos antes de usar el recuento.
"""
import re, os, json
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

LIC = (r'MIT|Apache[-\s]?2\.0|BSD[-\s]?\d(?:-Clause)?|ISC|AGPL[-\s]?3\.0|GPL[-\s]?[23]\.0|'
       r'LGPL[^)]{0,8}|MPL[-\s]?2\.0|EPL[-\s]?2\.0|OSL[-\s]?3\.0|EUPL[^)]{0,8}|'
       r'PolyForm[^)]{0,24}|Unlicense|GPLv[23]')
# nombre propio (mayuscula inicial, admite punto y guion) seguido de «(LICENCIA)»
RE_PROSA_LIC = re.compile(r'([A-Z][A-Za-z0-9.\-]{1,24}(?:\s+[A-Z][A-Za-z0-9.\-]{1,24}){0,2})'
                          r'\s*\((' + LIC + r')\)')
RE_URL = re.compile(r'github\.com/[A-Za-z0-9]')

CTRL = {
 "positivo_espera_3": [m[0] for m in RE_PROSA_LIC.findall(
    "Huly (Apache-2.0), Krayin (MIT), Apache OFBiz (Apache-2.0).")],
 "negativo_sin_licencia_espera_vacio": RE_PROSA_LIC.findall(
    "Odoo (community edition) y QloApps (version 1.6)"),
 "negativo_licencia_sin_nombre_espera_vacio": RE_PROSA_LIC.findall(
    "se publica bajo (MIT) sin titular"),
}

hallazgos = []
for f in FICHEROS:
    for i, l in enumerate(open(os.path.join(RAIZ, f), encoding='utf-8'), 1):
        if RE_URL.search(l):          # si la linea trae URL, el operador de slugs YA la ve
            continue
        for nombre, lic in RE_PROSA_LIC.findall(l):
            hallazgos.append({"fichero": f, "linea": i, "nombre": nombre.strip(),
                              "licencia_afirmada": lic, "texto": l.strip()[:190]})

por_nombre = {}
for h in hallazgos:
    por_nombre.setdefault(h["nombre"], []).append("%s:%d" % (h["fichero"], h["linea"]))

print(json.dumps({
 "CERO_RED": True,
 "CONTROLES": CTRL,
 "criterio": ("nombre propio + «(LICENCIA)» en una linea SIN `github.com/...`. "
              "Si la linea trae URL, el operador de slugs ya la cubre y no se cuenta."),
 "AFIRMACIONES_DE_LICENCIA_SIN_URL": len(hallazgos),
 "nombres_distintos": len(por_nombre),
 "los_tres_que_abrieron_la_clase": {n: por_nombre.get(n)
                                    for n in ("Huly", "Krayin", "Apache OFBiz")},
 "top_por_nombre": dict(sorted(por_nombre.items(), key=lambda kv: -len(kv[1]))[:25]),
 "detalle": hallazgos,
}, ensure_ascii=False, indent=1))
