#!/usr/bin/env python3
"""pasada 124 (travel) — define el ESTRATO del canal tree:0. CERO RED.
La nominacion 2 dijo "las ~20 filas de verticals/solutions.md"; el conteo real
es 336 slugs distintos (16x la estimacion). Se acota de forma REPRODUCIBLE:
filas de TABLA de verticals/solugions.md que traen slug Y token de licencia en
la MISMA linea, deduplicadas por slug, en orden de aparicion, las 30 primeras.
"""
import json, os, re

RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?=[)\s|`,.]|$)')
RE_LIC = re.compile(r'\b(MIT|Apache-?2\.?0?|BSD-?[23]?-?\w*|AGPL-?3\.?0?|LGPL-?[23]?\.?\d?|'
                    r'GPL-?[23]\.?0?|OSL-?3\.?0?|AFL-?3\.?0?|MPL-?2\.?0?|EPL-?2\.?0?|'
                    r'EUPL|Unlicense|CC0|ISC|PolyForm|BUSL|Elastic)\b', re.I)

def main():
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    p = os.path.join(raiz, "verticals", "solutions.md")
    vistos, estrato = set(), []
    with open(p, encoding="utf-8") as fh:
        for n, linea in enumerate(fh, 1):
            if not linea.lstrip().startswith("|"):
                continue
            ms = RE_SLUG.findall(linea)
            if not ms:
                continue
            lic = RE_LIC.search(linea)
            if not lic:
                continue
            for s in ms:
                s = s.rstrip(".)")
                if s.lower() in vistos:
                    continue
                vistos.add(s.lower())
                estrato.append({"slug": s, "linea": n,
                                "licencia_publicada": lic.group(1)})
                break
    print(json.dumps({"total_candidatos": len(estrato),
                      "estrato_30": estrato[:30]},
                     ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
