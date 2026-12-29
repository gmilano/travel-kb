#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Medida local -- pasada 116 (travel). Obligaciones 116 (re-derivar) y 133 (denominadores al sellar).

CERO RED. Solo lee los ocho ficheros de contenido del clon y los artefactos de pasadas
previas. Se ejecuta ANTES del sello.

115-D3: contar por RUTA en vez de por NOMBRE infla 51x => todo recuento de slugs se
deduplica POR NOMBRE.
114-D4: 5 slugs difieren solo en la caja => se informan las dos cifras, no una.
"""
import re, json, os, sys, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]

RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
RE_PATRON = re.compile(r'Patr.{0,4}n\s+(\d+)')
RE_OBLIG = re.compile(r'obligaci.{0,4}n(?:es)?\s+(\d+)', re.IGNORECASE)
# operador ESTRICTO de serie de ruido: solo marcado #NN, nunca letras (112-D6)
RE_RUIDO = re.compile(r'(?<![\w#])#(\d{1,4})(?![\w])')

por_fichero = {}
todos = set()
filas_con_slug = 0
for f in FICHEROS:
    p = os.path.join(RAIZ, f)
    txt = open(p, encoding='utf-8').read()
    slugs = set()
    for o, r in RE_SLUG.findall(txt):
        r = r.rstrip('.')
        if r.lower().endswith('.git'):
            r = r[:-4]
        slugs.add(f"{o}/{r}")
    por_fichero[f] = slugs
    todos |= slugs
    for linea in txt.splitlines():
        if linea.lstrip().startswith('|') and RE_SLUG.search(linea):
            filas_con_slug += 1

minus = {s.lower() for s in todos}

texto_todo = "\n".join(open(os.path.join(RAIZ, f), encoding='utf-8').read() for f in FICHEROS)
patrones = sorted({int(x) for x in RE_PATRON.findall(texto_todo)})
obligs = sorted({int(x) for x in RE_OBLIG.findall(texto_todo)})
ruido_estricto = sorted({int(x) for x in RE_RUIDO.findall(texto_todo)})

# control negativo del operador de patrones (obligacion 140): debe NO matchear
ctrl_neg = RE_PATRON.findall("Patron de diseno sin numero; Patrones varios")
ctrl_pos = RE_PATRON.findall("=> `Patrón 202`. y Patron 143")

# cabeceras de market.md (115-D8: contar con regex, no afirmar de palabra)
mkt = open(os.path.join(RAIZ, 'intel/market.md'), encoding='utf-8').read()
cab_opp = len(re.findall(r'^## Opportunities by region', mkt, re.M))
cab_reg = collections.Counter(re.findall(r'^### (North America|EMEA|APAC|LATAM|Global)\b', mkt, re.M))

# NOASSERTION declarado en los ficheros (nominacion 4)
noass = len(re.findall(r'NOASSERTION', texto_todo))

# 'sin fichero en N rutas' -- la clase de la nominacion 3, tal como la KB ya la escribe
sin_fichero_frases = len(re.findall(r'sin (?:ning[uú]n )?fichero', texto_todo, re.IGNORECASE))

out = {
 "slugs_distintos": len(todos),
 "slugs_distintos_minuscula": len(minus),
 "difieren_solo_en_caja": len(todos) - len(minus),
 "filas_de_tabla_que_citan_slug": filas_con_slug,
 "por_fichero": {k: len(v) for k, v in por_fichero.items()},
 "patron_maximo": patrones[-1] if patrones else None,
 "patron_siguiente": (patrones[-1] + 1) if patrones else None,
 "patrones_distintos": len(patrones),
 "huecos_en_la_serie_de_patrones": [n for n in range(1, (patrones[-1] if patrones else 0)) if n not in set(patrones)][:12],
 "obligacion_maxima": obligs[-1] if obligs else None,
 "obligacion_siguiente": (obligs[-1] + 1) if obligs else None,
 "ruido_maximo_ESTRICTO": ruido_estricto[-1] if ruido_estricto else None,
 "ruido_lecturas_ESTRICTAS": len(ruido_estricto),
 "control_negativo_patron_debe_ser_vacio": ctrl_neg,
 "control_positivo_patron_debe_traer_202_y_143": ctrl_pos,
 "market_cabeceras_opportunities": cab_opp,
 "market_cabeceras_region": dict(cab_reg),
 "menciones_NOASSERTION": noass,
 "frases_sin_fichero": sin_fichero_frases,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
