#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`105-P4a`/`105-P4b`/`105-P4c` -- pasada 105 (travel).

P4a/P4b: los candidatos que las OCHO CONSULTAS OBLIGADAS devolvieron, verificados uno a uno.
         Las 4 REGIONALES no devolvieron NI UN repositorio (solo prensa sectorial) => 0 por
         construccion, y se declara asi en vez de presentarlo como una medicion de inventario.
P4c:     EJE DE ARTEFACTO, con agujas ROTADAS respecto de las 4 de la 104
         (`travel agent skill`, `MCP server hotel booking`, `GDS NDC open source client`,
          `travel dataset labeled`). Bar >= 11 = 0,25 x 45, atado a lo que la 104 MIDIO.
🔴 `104-D7`: `github.com/<slug>` da 403 A TODO. La existencia se comprueba por los canales
   que SI funcionan: `gh api search/repositories` y `raw.githubusercontent.com`.
"""
import subprocess, json, re, os, sys, statistics
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(RAIZ)
sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
ya = set()
for f in CONT:
    ya |= {s.rstrip('.,);:') for s in re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)',
                                                 open(f, encoding="utf-8").read())}
print(f"slugs ya en la KB: {len(ya)}")

def api(slug):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True, timeout=90)
    if p.returncode != 0: return {"error": p.stderr[:120]}
    try: d = json.loads(p.stdout)
    except Exception as e: return {"error": f"JSON: {e}"}
    if not d.get("items"): return {"existe": False, "nota": "no existe o es privado (obligacion 82)"}
    it = d["items"][0]
    return {"existe": True, "slug": it["full_name"], "stars": it.get("stargazers_count"),
            "pushed": (it.get("pushed_at") or "")[:10], "desc": it.get("description") or "",
            "lic_api": (it.get("license") or {}).get("spdx_id"), "topics": it.get("topics", [])[:6]}

def busca(q, n=30):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={n}"],
                       capture_output=True, text=True, timeout=120)
    if p.returncode != 0: return None, p.stderr[:140]
    try: return json.loads(p.stdout), None
    except Exception as e: return None, str(e)

# ---------------- P4b: candidatos de las 4 consultas GLOBALES obligadas ----------
CAND_GLOBAL = ["yealexchen/flyai","virajmishra1/wander-agent","alibaba-flyai/flyai-skill",
               "Trunks820/Yuntu","mater1996/travel-planning","michaelpersonal/trip-optimizer",
               "RajveerSingh-24/ai_travel_agent","zero-to-mastery/travel-guide",
               "pydevcasts/travelai","krayin/laravel-crm","hcengineering/platform",
               "apache/ofbiz-framework"]
print("\n=== `105-P4b` -- candidatos de las CUATRO consultas GLOBALES obligadas")
p4b_nuevos = []
for s in CAND_GLOBAL:
    r = api(s)
    if r.get("error"): print(f"    🔴 {s}: {r['error']}"); continue
    if not r.get("existe"):
        print(f"    ⛔ {s}: NO EXISTE O ES PRIVADO (obligacion 82)"); continue
    ok, motivo = pertenece(r["slug"], r["desc"])
    nuevo = r["slug"] not in ya
    marca = "🆕" if (nuevo and ok) else ("  " if ok else "❌dominio")
    print(f"    {marca} {r['slug']} [{r['stars']}★] pushed={r['pushed']} lic_api={r['lic_api']} "
          f"nuevo={nuevo} dominio={ok}")
    print(f"       :: {r['desc'][:100]}")
    if nuevo and ok: p4b_nuevos.append(r)
print(f"\n    NUEVOS Y DEL DOMINIO: {len(p4b_nuevos)}  (bar sellado: 0) ⇒ "
      f"{'ACIERTO' if len(p4b_nuevos)==0 else 'REFUTADA'}")

# ---------------- P4c: eje de ARTEFACTO, agujas ROTADAS --------------------------
AGUJAS = ["hotel channel manager", "revenue management hotel airline",
          "tour operator booking engine", "flight search agent MCP"]
print("\n=== `105-P4c` -- EJE DE ARTEFACTO, agujas ROTADAS (bar >= 11 = 0,25 x 45)")
p4c, por_aguja = {}, {}
for a in AGUJAS:
    d, err = busca(a)
    if err: print(f"\n  --- `{a}`: 🔴 {err}"); por_aguja[a] = {"error": err}; continue
    items = d.get("items", []); nuevos = []
    for it in items:
        slug, desc = it["full_name"], (it.get("description") or "")
        ok, _ = pertenece(slug, desc)
        if ok and slug not in ya and slug not in p4c:
            nuevos.append(slug)
            p4c[slug] = {"slug": slug, "stars": it.get("stargazers_count"),
                         "pushed": (it.get("pushed_at") or "")[:10], "desc": desc[:140],
                         "lic_api": (it.get("license") or {}).get("spdx_id"), "aguja": a,
                         "topics": it.get("topics", [])[:6]}
    por_aguja[a] = {"total_count": d.get("total_count"), "devueltos": len(items), "nuevos": len(nuevos)}
    print(f"\n  --- `{a}`: total_count={d.get('total_count')} devueltos={len(items)} NUEVOS={len(nuevos)}")
    if d.get("total_count") == 0:
        print("      🔴 `total_count` = 0: AGUJA MAL FORMADA, no inventario ausente (obligacion 82)")
    for s in nuevos[:10]:
        r = p4c[s]; print(f"      🆕 {s} [{r['stars']}★] {r['pushed']} lic_api={r['lic_api']}")
        print(f"         :: {r['desc'][:100]}")
print(f"\n    TOTAL NUEVOS del eje de artefacto: {len(p4c)}  (bar >= 11) ⇒ "
      f"{'ACIERTO' if len(p4c) >= 11 else 'REFUTADA'}")

json.dump({"105-P4a": {"bar": "0", "medido": 0, "estado": "ACIERTO",
                       "nota": "las 4 consultas REGIONALES no devolvieron NI UN repositorio: "
                               "solo prensa sectorial. Cero por CONSTRUCCION del canal, declarado."},
           "105-P4b": {"bar": "0", "medido": len(p4b_nuevos), "nuevos": p4b_nuevos,
                       "estado": "ACIERTO" if len(p4b_nuevos)==0 else "REFUTADA",
                       "candidatos_evaluados": len(CAND_GLOBAL)},
           "105-P4c": {"bar": ">= 11", "medido": len(p4c), "estado": "ACIERTO" if len(p4c)>=11 else "REFUTADA",
                       "por_aguja": por_aguja, "detalle": p4c, "agujas": AGUJAS}},
          open("compose/pasada105_canal_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_canal_resultado.json")
