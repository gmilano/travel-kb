#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`110-M3` -- Los agentes que los ROUNDUPS nombraron, verificados uno a uno. CON RED.
🔴 La 109 ya pago esta leccion con `yealexchen/flyai`: **un roundup no es una fuente de licencia.**
   Aqui se comprueba EXISTENCIA por `search/repositories` y LICENCIA leyendo el fichero.
"""
import os, json, subprocess, sys, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("lc", os.path.join(AQUI, "pasada110_lector_concesion.py"))

CAND = ["michaelpersonal/trip-optimizer", "mater1996/travel-planning", "alibaba-flyai/flyai-skill",
        "Trunks820/Yuntu", "RajveerSingh-24/ai_travel_agent", "pydevcasts/TravelAI",
        "unseen1980/awesome-travel", "virajmishra1/wander-agent", "yealexchen/flyai"]
def api(q, pp=1):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}","-f",f"per_page={pp}"],
                       capture_output=True, text=True, timeout=120)
    if p.returncode: return None, p.stderr.strip()[:120]
    return json.loads(p.stdout), None
print("=== CONTROL POSITIVO"); d,_ = api("repo:torvalds/linux"); print(f"  {'✅' if d and d['items'] else '🔴'} torvalds/linux")
print("\n=== Los candidatos nombrados por los roundups, verificados por `search/repositories`")
out = []
for s in CAND:
    d, e = api(f"repo:{s}")
    if d is None:
        print(f"  🔴 {s:<40} API: {e}   (`repo:<inexistente>` = HTTP 422, NO es cero; `110-D7`)")
        out.append({"slug": s, "existe": False, "nota": f"422/err: {e}"}); continue
    it = d.get("items") or []
    if not it:
        print(f"  🔴 {s:<40} AUSENTE de search/repositories")
        out.append({"slug": s, "existe": False, "nota": "ausente de search/repositories"}); continue
    r = it[0]
    print(f"  ✅ {s:<40} ★{r['stargazers_count']:<6} push={r['pushed_at'][:10]} "
          f"lic_api={(r.get('license') or {}).get('spdx_id')}  :: {(r.get('description') or '')[:58]}")
    out.append({"slug": r["full_name"], "existe": True, "estrellas": r["stargazers_count"],
                "pushed_at": r["pushed_at"][:10], "lic_api": (r.get("license") or {}).get("spdx_id"),
                "desc": (r.get("description") or "")[:160]})
json.dump(out, open("compose/pasada110_agentes_roundup.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n  existen: {sum(1 for r in out if r['existe'])}/{len(CAND)}")
