#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Canal API vs canal CONSULTA -- pasada 101 (travel).

🔴 DECLARADO ANTES DE CORRER: este canal **NO es creditable a `101-P3b`**, que se
sella sobre las 4 CONSULTAS GLOBALES OBLIGADAS. Obligacion 92: un rojo (o un
verde) por un mecanismo distinto del nombrado se puntua como FALLO. Esto se corre
para contestar una pregunta DISTINTA y nueva:

   ¿esta saturado el INVENTARIO o solo estan gastadas las CONSULTAS?

Si la API devuelve repositorios de travel que las 8 consultas no han devuelto en
18 pasadas, entonces la saturacion regional que esta KB lleva 18 pasadas
declarando es **una propiedad del canal de busqueda, no del mundo**, y eso cambia
que hacer con ella.

🔴 `100-D5` / `Patron 136`: NO se filtra por palabra de dominio en el slug. Se
   ordena por estrellas y se imprime TODO para que el descarte sea auditable.
"""
import subprocess, json, re, os, collections

F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
CORPUS = "\n".join(open(f, encoding="utf-8").read() for f in F).lower()

CONSULTAS = [
    "travel agent AI pushed:>2026-10-01 stars:>20",
    "itinerary planner LLM pushed:>2026-10-01 stars:>20",
    "hotel booking agent pushed:>2026-09-01 stars:>10",
    "flight search MCP pushed:>2026-09-01 stars:>5",
    "tourism AI assistant pushed:>2026-09-01 stars:>5",
]

def api(q):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","per_page=40"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  🔴 API fallo: {r.stderr.strip()[:120]}"); return []
    try: return json.loads(r.stdout).get("items") or []
    except Exception: return []

nuevos, vistos = {}, 0
for q in CONSULTAS:
    items = api(q)
    print(f"\n  `{q}` -> {len(items)} items")
    for i in items:
        vistos += 1
        slug = i["full_name"]
        if slug.lower() in CORPUS: continue
        nuevos[slug] = {
            "slug": slug, "stars": i.get("stargazers_count"),
            "pushed_at": (i.get("pushed_at") or "")[:10],
            "api_license": ((i.get("license") or {}).get("spdx_id")),
            "desc": (i.get("description") or "")[:150],
            "consulta": q,
        }
print(f"\n{'='*78}")
print(f"items vistos: {vistos} · NO publicados en los 8 ficheros: {len(nuevos)}")
print(f"{'='*78}")
for s, d in sorted(nuevos.items(), key=lambda x: -(x[1]["stars"] or 0)):
    print(f"  {d['stars']:>6}★ {s:<52} {str(d['api_license']):<16} push {d['pushed_at']}")
    print(f"          {d['desc']}")
json.dump(nuevos, open("compose/pasada101_canal_api.json","w"), indent=1, ensure_ascii=False)
print("\n  escrito compose/pasada101_canal_api.json")
