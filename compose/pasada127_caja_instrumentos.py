#!/usr/bin/env python3 -I
# -*- coding: utf-8 -*-
"""pasada 127 (travel) -- `127-P2b`: ¿que instrumentos comparan FAMILIAS DE LICENCIA
con un matcher SENSIBLE a caja? CERO RED.

La nominacion 2 dice que `familia()` es sensible a caja. Esto lo VERIFICA en el codigo
en vez de creerlo, y busca donde vive el riesgo de verdad.
"""
import os, re, json

R = os.path.dirname(os.path.abspath(__file__))

# nombres de familia que, comparados SIN re.I / SIN tr, son sensibles a caja
FAMILIAS = r'(Apache License|MIT License|GNU GENERAL PUBLIC|GNU LESSER|GNU AFFERO|' \
           r'BSD 3-Clause|BSD 2-Clause|ISC License|Mozilla Public License|' \
           r'Eclipse Public License|Open Software License|apache license|mit license)'

insensible = []   # usa re.I, tr A-Z a-z, .lower() o nocasematch
sensible = []     # compara literal sin normalizar

for nom in sorted(os.listdir(R)):
    p = os.path.join(R, nom)
    if not os.path.isfile(p) or not nom.endswith((".py", ".sh")):
        continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    if not re.search(FAMILIAS, txt):
        continue
    normaliza = bool(re.search(r're\.I\b|re\.IGNORECASE|tr \'?A-Z|\.lower\(\)|'
                               r'nocasematch|grep -i|--ignore-case', txt))
    fila = {"instrumento": nom,
            "familias_citadas": sorted(set(re.findall(FAMILIAS, txt)))[:6],
            "normaliza_caja": normaliza}
    (insensible if normaliza else sensible).append(fila)

out = {"total_instrumentos_que_comparan_familias": len(insensible) + len(sensible),
       "INSENSIBLES_a_caja": len(insensible),
       "SENSIBLES_a_caja": len(sensible),
       "sensibles": sensible,
       "insensibles": [x["instrumento"] for x in insensible]}
print(json.dumps(out, ensure_ascii=False, indent=1))
