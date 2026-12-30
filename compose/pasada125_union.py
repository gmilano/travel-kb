#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 125 (travel) -- 125-D5: la poblacion de `125-P6` se construyo con UNA frase
("sin concesi") y el corpus usa al menos DOS. Se recompone la UNION y se declara que
es un SUPERCONJUNTO por co-ocurrencia EN LINEA, no por predicacion (124-M1).
CERO RED: solo escribe la lista.
"""
import re, glob, json, io
NO = {"main","master","develop","dev","docs","src","blob","tree","raw"}
d = {}
for f in glob.glob("**/*.md", recursive=True):
    if f.startswith("compose/predictions_pasada125"): continue
    for i, l in enumerate(io.open(f, encoding="utf-8"), 1):
        low = l.lower()
        for fr in ("sin concesi", "sin licencia"):
            if fr not in low: continue
            for m in re.findall(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)', l):
                if m[0].lower() in NO or m[1].lower().endswith((".md",".txt",".json")): continue
                s = "%s/%s" % m
                d.setdefault(s, {"frases": set(), "donde": []})
                d[s]["frases"].add(fr)
                if len(d[s]["donde"]) < 2: d[s]["donde"].append("%s:%d" % (f, i))
out = {s: {"frases": sorted(v["frases"]), "donde": v["donde"]} for s, v in sorted(d.items())}
io.open("compose/pasada125_union.json", "w", encoding="utf-8").write(
    json.dumps({"n": len(out), "slugs": out}, ensure_ascii=False, indent=1))
for s in out: print(s)
