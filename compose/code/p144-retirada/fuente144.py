#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Para cada celda retirable: ¿de DONDE sale la familia que la sustituye? CERO RED.
`144-P3` sello que retirar sin citar la fuente es cambiar un dato sin fuente."""
import re, json
FICH8 = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
# vocabulario ANCHO (`Patron 302` de la 143): incluye la capa de DATOS
FAM = re.compile(r"\b(MIT|Apache-?2\.0|BSD-?[234]-Clause|BSD-?2|BSD-?3|AGPL-?3\.0|GPL-?3\.0|GPL-?2\.0"
                 r"|LGPL-?3\.0|LGPL-?2\.1|MPL-?2\.0|OSL-?3\.0|AFL-?3\.0|EPL-?2\.0|ISC|Unlicense|Zlib"
                 r"|CC0(?:-1\.0)?|CC[- ]?BY(?:-NC)?(?:-SA)?(?:-ND)?(?:[- ]?[34]\.0)?|EUPL-?1\.2"
                 r"|UPL-?1\.0|ODbL(?:-1\.0)?|ODC-?BY|PDDL|Artistic-?2\.0|WTFPL)\b", re.I)
AUS = re.compile(r"(sin\s+(archivo\s+de\s+)?licencia|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
                 r"|sin\s+concesi[oó]n|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
                 r"|no\s+(tiene|hay)\s+licencia|SIN\s+ARCHIVO\s+DE\s+LICENCIA)", re.I)

d = json.load(open("compose/code/p144-retirada/claseB144.json"))
slugs = sorted({c["slug"] for c in d["retirables"]})

print("=== FUENTE DE LA FAMILIA PARA CADA SLUG RETIRABLE (vocabulario ANCHO, `Patron 302`) ===")
fuentes = {}
for s in slugs:
    hits = []
    for f in FICH8:
        for n, l in enumerate(open(f, encoding="utf-8"), 1):
            if s not in l: continue
            if AUS.search(l): continue          # una celda de ausencia no es fuente de familia
            fams = {m.group(0).upper().replace(" ", "-") for m in FAM.finditer(l)}
            if fams:
                hits.append((f, n, sorted(fams), re.sub(r"\s+", " ", l.strip())[:120]))
    fuentes[s] = hits
    print(f"\n--- {s} : {len(hits)} celdas con familia ---")
    for f, n, fams, frag in hits[:5]:
        print(f"    {f}:{n:<6} {','.join(fams):34s} {frag[:100]}")
    if not hits:
        print("    🔴 NINGUNA. No hay familia citable sin red -> NO se retira (trampa del sobre).")
json.dump({k: [{"fichero": a, "linea": b, "familias": c} for a, b, c, _ in v]
           for k, v in fuentes.items()},
          open("compose/code/p144-retirada/fuente144.json", "w"), indent=1, ensure_ascii=False)
