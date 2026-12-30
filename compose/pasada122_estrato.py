#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""122-M3 (travel). CERO RED. Extrae el ESTRATO que 122-P1/P2 van a sondear:
los slugs que esta KB publica con una familia que su propio lector NO PUEDE
devolver (OSL/AFL/EPL/PolyForm/SSPL/Zlib) o que el lector SOMBREA (LGPL/EUPL).

89-D7 / 87-D1: `owner/repo` y `dir/fichero.md` son LA MISMA FORMA. El slug se
toma SOLO de una URL `github.com/<owner>/<repo>` en la MISMA linea; nunca de
una cadena con forma de slug.
"""
import re, json, os, collections

RAIZ = "/tmp/travel-kb"
OCHO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
FAM = r'\b(OSL-3\.0|AFL-3\.0|EPL-2\.0|EPL-1\.0|LGPL-3\.0|LGPL-2\.1|LGPL|EUPL-1\.2|EUPL|PolyForm[A-Za-z-]*|SSPL-1\.0|Zlib)\b'
SLUG = r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?)/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?)'

por_slug = collections.defaultdict(lambda: {"familias": set(), "lineas": []})
lineas_fam_sin_slug = 0
for f in OCHO:
    for n, l in enumerate(open(os.path.join(RAIZ, f), encoding='utf-8'), 1):
        fams = set(re.findall(FAM, l))
        if not fams: continue
        slugs = {"%s/%s" % (o, r) for o, r in re.findall(SLUG, l)}
        if not slugs:
            lineas_fam_sin_slug += 1
            continue
        for s in slugs:
            por_slug[s]["familias"] |= fams
            if len(por_slug[s]["lineas"]) < 2:
                por_slug[s]["lineas"].append("%s:%d" % (f, n))

res = {s: {"familias_afirmadas": sorted(v["familias"]), "ejemplos": v["lineas"]}
       for s, v in sorted(por_slug.items())}
out = {"CERO_RED": True, "pasada": 122, "instrumento": "122-M3 (estrato del sondeo)",
       "slugs_distintos": len(res),
       "lineas_con_familia_y_SIN_url_descartadas": lineas_fam_sin_slug,
       "NOTA_87_D1": "slug tomado solo de github.com/<o>/<r> en la MISMA linea",
       "estrato": res}
print(json.dumps(out, ensure_ascii=False, indent=1))
