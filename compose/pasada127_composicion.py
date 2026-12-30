#!/usr/bin/env python3 -I
# -*- coding: utf-8 -*-
"""pasada 127 (travel) -- COMPOSICION, no veredicto. CERO RED.

La nominacion 1 ordena: «Sellese el bar TRAS contar la distribucion de bytes y de
verbos». Esto cuenta eso y NADA MAS: no clasifica, no concede, no puntua.
Metodo heredado de `125-M2` (contar la composicion antes de poner el bar).
"""
import os, re, json

R = os.path.dirname(os.path.abspath(__file__))
CUERPOS = os.path.join(R, "pasada126_cuerpos")

# Verbos de OTORGAMIENTO (primera persona del otorgante) vs. PUNTEROS (remiten)
VERBOS_OTORGAN = [
    ("MIT_hereby",      r'Permission is hereby granted'),
    ("ISC_permission",  r'Permission to use, copy, modify'),
    ("BSD_redistrib",   r'Redistribution and use in source and binary forms'),
    ("APACHE_grants",   r'hereby grants to You a perpetual|hereby grants? You|Contributor hereby grants'),
    ("GPL_articulado",  r'TERMS AND CONDITIONS|You may copy and distribute|Each licensee is addressed'),
    ("OSL_grants",      r'Licensor hereby grants You'),
    ("UNLICENSE_dedic", r'free and unencumbered software released into the public domain'),
    ("CC_grants",       r'Licensor hereby grants You a worldwide'),
]
PUNTEROS = [
    ("PTR_obtain_copy", r'You may obtain a copy of the Licen[cs]e at'),
    ("PTR_compliance",  r'except in compliance with the Licen[cs]e'),
    ("PTR_see_file",    r'[Ss]ee (the )?(file )?(`)?(LICEN[CS]E|COPYING)'),
    ("PTR_licensed_un", r'[Ii]s licen[cs]ed under the'),
    ("PTR_terms_of",    r'under the terms of the GNU'),
]
NO_CONCEDE = [
    ("NEG_rights_res",  r'All rights reserved'),
    ("NEG_proprietary", r'Proprietary'),
    ("NEG_plantilla",   r'COPYRIGHT HOLDER|^YEAR:'),
]

out = {"n_cuerpos": 0, "ficheros": [], "totales": {}}
for nom in sorted(os.listdir(CUERPOS)):
    p = os.path.join(CUERPOS, nom)
    if not os.path.isfile(p):
        continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    fila = {
        "fichero": nom,
        "bytes": os.path.getsize(p),
        "lineas": txt.count("\n") + 1,
        "titulo_3_lineas": " \u00b7 ".join(
            [l.strip() for l in txt.splitlines() if l.strip()][:3])[:150],
        "otorgan": [k for k, pat in VERBOS_OTORGAN if re.search(pat, txt, re.M)],
        "punteros": [k for k, pat in PUNTEROS if re.search(pat, txt, re.M)],
        "niegan":   [k for k, pat in NO_CONCEDE if re.search(pat, txt, re.M)],
    }
    out["ficheros"].append(fila)
    out["n_cuerpos"] += 1

for clave in ("otorgan", "punteros", "niegan"):
    t = {}
    for f in out["ficheros"]:
        for k in f[clave]:
            t[k] = t.get(k, 0) + 1
    out["totales"][clave] = t

bs = sorted(f["bytes"] for f in out["ficheros"])
out["distribucion_bytes"] = {"min": bs[0], "max": bs[-1],
                             "mediana": bs[len(bs) // 2], "todos": bs}
out["con_verbo_de_otorgamiento"] = sum(1 for f in out["ficheros"] if f["otorgan"])
out["solo_puntero"] = sum(1 for f in out["ficheros"]
                          if not f["otorgan"] and f["punteros"])
print(json.dumps(out, ensure_ascii=False, indent=1))
