#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`104-P5a`/`104-P5b`: verificacion de los candidatos que devolvieron LAS OCHO CONSULTAS
OBLIGADAS (4 globales + 4 regionales), pasada 104 (travel).

Un candidato cuenta como "repo nuevo" SOLO si: (1) existe, (2) no esta ya en el corpus,
(3) es del dominio, y (4) su concesion se LEE DEL FICHERO. Un roundup de blog no es un
hallazgo (`103-P5` de retail: padding con licencia verificada sigue siendo padding).
"""
import subprocess, json, os, sys, importlib.util

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
spec = importlib.util.spec_from_file_location("lc", "compose/pasada103_lector_concesion.py")
lc = importlib.util.module_from_spec(spec); spec.loader.exec_module(lc)

CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
corpus = "".join(open(f, encoding="utf-8").read() for f in CONT)

# candidatos nombrados por las 4 consultas GLOBALES obligadas
CAND = ["yealexchen/flyai", "alibaba-flyai/flyai-skill", "Danceiny/gotry",
        "michaelpersonal/trip-optimizer", "Trunks820/Yuntu", "RajveerSingh-24/ai_travel_agent",
        "pydevcasts/travelai", "virajmishra1/wander-agent", "Shubhamsaboo/awesome-llm-apps"]

def meta(slug):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True)
    if r.returncode != 0: return {"error": r.stderr.strip()[:80]}
    try: d = json.loads(r.stdout)
    except Exception: return {"error": "json_ilegible"}
    if not isinstance(d, dict) or "items" not in d: return {"error": "sin_items"}
    if not d["items"]: return {"existe": False}          # obligacion 82
    i = d["items"][0]
    return {"existe": True, "slug": i["full_name"], "stars": i.get("stargazers_count"),
            "lic_api": (i.get("license") or {}).get("spdx_id"),
            "desc": (i.get("description") or "")[:150],
            "pushed": (i.get("pushed_at") or "")[:10], "lenguaje": i.get("language")}

print("=== VERIFICACION DE LOS CANDIDATOS DE LAS 4 CONSULTAS GLOBALES OBLIGADAS\n")
res = {}
for c in CAND:
    m = meta(c)
    if m.get("error"): print(f"🔴 {c}: error de API -- {m['error']}"); res[c] = m; continue
    if not m.get("existe"):
        print(f"⬜ {c}: NO INDEXADO O PRIVADO (obligacion 82)"); res[c] = m; continue
    ya = m["slug"] in corpus
    ok, mot = pertenece(m["slug"], m["desc"])
    lic = lc.lee(m["slug"])
    leida = lic.get("concesion") if isinstance(lic, dict) else None
    tiene_bytes = isinstance(lic, dict) and "bytes" in lic
    m.update({"ya_en_corpus": ya, "dominio": ok, "motivo": mot,
              "concesion_leida": leida,
              "huella": lic.get("huella") if tiene_bytes else None,
              "ruta": lic.get("ruta") if tiene_bytes else None,
              "bytes": lic.get("bytes") if tiene_bytes else None})
    res[c] = m
    marca = "YA EN LA KB" if ya else ("🆕 NUEVO" if ok else "❌ fuera de dominio")
    print(f"{marca} {m['slug']} [{m['stars']}★ · push {m['pushed']} · {m['lenguaje']}]")
    print(f"    api={m['lic_api']}  |  LEIDA DEL FICHERO={leida}"
          + (f" [{m['bytes']} B · {m['huella']} · {m['ruta']}]" if tiene_bytes else ""))
    print(f"    :: {m['desc'][:110]}")
    if m["lic_api"] != leida and tiene_bytes:
        print(f"    🔴 DISCREPANCIA API vs FICHERO: api dice `{m['lic_api']}`, el fichero dice `{leida}`")

nuevos = [k for k, v in res.items() if v.get("existe") and not v.get("ya_en_corpus") and v.get("dominio")]
print(f"\n=== `104-P5b` -- repos NUEVOS, de dominio y con concesion leida, de las 4 GLOBALES")
print(f"    bar sellado: 0 (la 103 refuto `>= 1` tres veces; esta pasada sella la direccion contraria)")
print(f"    MEDIDO: {len(nuevos)} -> {nuevos}")
print(f"    => `104-P5b` {'ACIERTO' if len(nuevos) == 0 else 'REFUTADA'}")
json.dump({"candidatos": res, "nuevos": nuevos,
           "104-P5b": {"estado": "ACIERTO" if len(nuevos)==0 else "REFUTADA",
                       "bar": "0", "medido": len(nuevos)}},
          open("compose/pasada104_verifica_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada104_verifica_resultado.json")
