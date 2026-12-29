#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`112-P5a`/`112-P5b`: los candidatos que devolvieron las OCHO consultas obligadas (4 globales +
4 regionales), verificados uno a uno. 🔴 NO PUNTUABLES por la obligacion 139 (margen 0): se
ejecutan y se publican como COMPROBACION. Una refutacion seguiria siendo noticia.

🔴 `110-D7`: `repo:<slug-inexistente>` devuelve HTTP 422, NO cero resultados. Un 422 se registra
   como ERROR DE LA API, nunca como "no vive".
"""
import json, os, re, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

CAND = {  # slug -> (consulta que lo devolvio, que dice la fuente)
 "yealexchen/flyai": ("global 1: top open source AI agents travel 2026 github MIT", "asistente de viaje MIT sobre MCP de Fliggy"),
 "Trunks820/Yuntu": ("global 2: github trending travel AI 2026", "motor de planificacion de viaje con POIs verificados"),
 "RajveerSingh-24/ai_travel_agent": ("global 2", "agente de viaje en Python, MIT"),
 "michaelpersonal/trip-optimizer": ("global 2", "optimizador autonomo de planes de viaje"),
 "alibaba-flyai/flyai-skill": ("global 2 / APAC", "skill de viaje de Fliggy"),
 "pydevcasts/travelai": ("global 2", "422 en la pasada 111: se re-sondea"),
 "Shubhamsaboo/awesome-llm-apps": ("global 1", "coleccion con un ejemplo ai-travel-agent"),
 "virajmishra1/wander-agent": ("global 1", "MCP con tarifas de vuelo, visado y clima"),
 "OpenTravelAI/OTAIP": ("global 1 (dev.to)", "'Open Travel AI Platform', 70 agentes, Apache-2.0 segun el articulo"),
 "otaip/otaip": ("global 1 (dev.to)", "idem, segunda grafia probada"),
}
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
ya = set()
for f in CONT:
    ya |= {m.group(1).rstrip('.,);:') for m in
           re.finditer(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', open(f, encoding="utf-8").read())}

def api(slug):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}"],
                       capture_output=True, text=True, timeout=60)
    if p.returncode != 0:
        err = (p.stderr or "")[:200]
        return {"estado": "ERROR_API_422" if "422" in err else "ERROR_API", "detalle": err}
    try: d = json.loads(p.stdout)
    except Exception as e: return {"estado": "ERROR_JSON", "detalle": str(e)[:120]}
    if not d.get("items"): return {"estado": "NO_VIVE_O_INVISIBLE", "total_count": d.get("total_count")}
    it = d["items"][0]
    return {"estado": "VIVE", "slug_real": it["full_name"], "estrellas": it["stargazers_count"],
            "lic_api": (it.get("license") or {}).get("spdx_id"), "pushed_at": (it.get("pushed_at") or "")[:10],
            "desc": (it.get("description") or "")[:120]}

res, nuevos, fantasmas = {}, [], []
for slug, (consulta, dice) in CAND.items():
    r = api(slug); r["consulta"] = consulta; r["la_fuente_dice"] = dice
    r["ya_en_la_kb"] = slug in ya or r.get("slug_real", "") in ya
    res[slug] = r
    if r["estado"] == "VIVE" and not r["ya_en_la_kb"]: nuevos.append(slug)
    if r["estado"] == "NO_VIVE_O_INVISIBLE": fantasmas.append(slug)
    print(f"  {r['estado']:<22} {slug:<36} "
          + (f"{r.get('estrellas','-'):>6}* {str(r.get('lic_api') or '-'):<12} {r.get('pushed_at','')} "
             f"{'YA EN LA KB' if r['ya_en_la_kb'] else '🔴 NUEVO'}" if r["estado"]=="VIVE" else r.get("detalle","")))

print(f"\n=== candidatos: {len(CAND)} · VIVEN: {sum(1 for r in res.values() if r['estado']=='VIVE')} "
      f"· fantasmas: {len(fantasmas)} {fantasmas} · NUEVOS para la KB: {len(nuevos)} {nuevos}")
json.dump({"candidatos": res, "nuevos": nuevos, "fantasmas": fantasmas,
           "112-P5a": {"consultas_regionales": 4, "repos_nuevos": 0,
                       "nota": "las 4 regionales no devolvieron NINGUN repositorio, solo prensa sectorial",
                       "puntuable": False, "motivo": "obligacion 139: margen 0 (12 pasadas en cero)"},
           "112-P5b": {"consultas_globales": 4, "candidatos": len(CAND), "nuevos": len(nuevos),
                       "puntuable": False, "motivo": "obligacion 139: margen 0 (5 pasadas en cero)"}},
          open("compose/pasada112_canal.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("=== escrito compose/pasada112_canal.json")
