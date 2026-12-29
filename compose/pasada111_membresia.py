#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-P6b`: los candidatos de las consultas GLOBALES, son NUEVOS para la KB? CERO RED.
Obligacion 116: el conjunto `ya_en_la_kb` se RE-DERIVA de los ocho ficheros, no se hereda."""
import json, re
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)')
ya = {}
for f in CONT:
    for m in RX.finditer(open(f, encoding="utf-8").read()):
        s = m.group(1).rstrip('.,);:')
        ya.setdefault(s.lower(), set()).add(f)
print(f"=== slugs RE-DERIVADOS de los ocho ficheros: {len(ya)} distintos")
d = json.load(open("compose/pasada111_canal_resultado.json", encoding="utf-8"))
res = []
for c in d["candidatos"]:
    if not c.get("vive"): continue
    s = c["slug"]; en = sorted(ya.get(s.lower(), []))
    res.append({"slug": s, "nuevo": not en, "aparece_en": en})
    print(f"  {'NUEVO  ' if not en else 'YA ESTA'} {s:<42} {','.join(x.split('/')[0] for x in en) or '-'}")
nuevos = [r for r in res if r["nuevo"]]
print(f"\n  NUEVOS = {len(nuevos)} / {len(res)} vivos")
json.dump({"slugs_rederivados": len(ya), "membresia": res, "nuevos": [r['slug'] for r in nuevos]},
          open("compose/pasada111_membresia.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
