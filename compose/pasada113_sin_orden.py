#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`113-M3`: `in:name` no recupero NADA (`113-M2`, 0 de 25). Si el mecanismo es el ORDEN POR
ESTRELLAS y no el alcance del match, entonces QUITAR `sort=stars` (relevancia por defecto de
GitHub) debe recuperar miembros. Se prueba sobre las dos agujas con recall 0 y mas miembros en
corpus: `NDC` (11) y `VDS` (4). MEDIDO, NO SELLADO."""
import json, os, re, subprocess, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)')
corpus = set()
for f in CONT:
    corpus |= {m.group(1).rstrip('.,);:').lower() for m in RX.finditer(open(f, encoding="utf-8").read())}
INN = json.load(open("compose/pasada113_in_name.json", encoding="utf-8"))

def busca(q, extra):
    cmd = ["gh","api","-X","GET","search/repositories","-f",f"q={q}","-f","per_page=30"] + extra
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0: return None, (r.stderr or "")[:200]
    try: d = json.loads(r.stdout)
    except Exception as e: return None, f"json: {e}"
    if not isinstance(d, dict) or "items" not in d: return None, f"forma: {str(d)[:120]}"
    return d, None

out = {}
for t in ("NDC", "VDS"):
    miembros = set(INN[t]["miembros_en_corpus"])
    for etiq, q, extra in (("SIN sort (relevancia)", t, []),
                           ("SIN sort + in:name", f"{t} in:name", [])):
        d, err = busca(q, extra)
        if err: print(f"🔴 `{q}` [{etiq}] ERROR: {err}"); continue
        slugs = [it["full_name"] for it in d["items"]]
        rec = len(miembros & {s.lower() for s in slugs})
        print(f"\n=== `{q}` [{etiq}]  total_count={d.get('total_count')}  devueltos={len(slugs)}")
        print(f"    RECALL sobre los {len(miembros)} miembros de la KB: {rec}")
        for it in d["items"]:
            marca = "✅KB" if it["full_name"].lower() in corpus else "   "
            print(f"  {marca} {it['full_name']:<46} {it['stargazers_count']:>6}* "
                  f"{(it.get('description') or '')[:74]}")
        out[f"{t}|{etiq}"] = {"total_count": d.get("total_count"), "recall": rec,
                             "miembros": len(miembros), "slugs": slugs}
        time.sleep(2)
json.dump(out, open("compose/pasada113_sin_orden.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
