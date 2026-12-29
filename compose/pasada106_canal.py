#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`106-P4` -- las OCHO consultas obligadas. Verificacion de candidatos.

🔴 `104-D7`: `github.com/<slug>` devuelve 403 A TODO. La existencia se comprueba por
   `gh api search/repositories` y por `raw.githubusercontent.com`.
🔴 La licencia se LEE DEL FICHERO con `pasada105_lector_extendido`, nunca del campo `license`
   de la API (que `retail` midio mal en 2 de 11 filas, las dos en direccion permisiva).
🔴 `pertenece()` se usa como filtro de ADMISION (`Patron 154`), que es para lo que sirve.
"""
import subprocess, json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
from pasada105_lector_extendido import lee

# Candidatos SALIDOS DE LAS OCHO CONSULTAS, con la consulta que los produjo
CAND = {
 "yealexchen/flyai":                    "global: open source AI agents travel MIT",
 "alibaba-flyai/flyai-skill":           "global: github trending travel AI",
 "zero-to-mastery/travel-guide":        "global: github trending travel AI",
 "Trunks820/Yuntu":                     "global: github trending travel AI",
 "michaelpersonal/trip-optimizer":      "global: github trending travel AI",
 "RajveerSingh-24/ai_travel_agent":     "global: github trending travel AI",
 "pydevcasts/travelai":                 "global: github trending travel AI",
 "virajmishra1/wander-agent":           "global: open source AI agents travel MIT",
 "aatudoz/Digital-Travel-Credential-PKI-Simulation": "aguja de ruido #46 (DTC)",
}
BUSQUEDAS_SLUG = ["OTAIP open travel ai platform", "HAIP hotel ai platform property management",
                  "open travel ai platform agents", "hotel ai platform apache pms"]

def api(slug):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True, timeout=90)
    if p.returncode != 0: return None
    try:
        d = json.loads(p.stdout)
        if d.get("items"):
            it = d["items"][0]
            return {"full_name": it["full_name"], "stars": it.get("stargazers_count"),
                    "pushed": (it.get("pushed_at") or "")[:10], "desc": it.get("description"),
                    "lic_api": (it.get("license") or {}).get("spdx_id")}
    except Exception: return None
    return None

def busca(q, n=12):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={n}"],
                       capture_output=True, text=True, timeout=120)
    if p.returncode != 0: return []
    try: return json.loads(p.stdout).get("items", [])
    except Exception: return []

print("=== CONTROLES del canal (104-D7), ANTES de todo veredicto")
cp = api("motis-project/motis"); cn = api("gmilano/no-existe-ni-existira-106")
print(f"  POSITIVO motis-project/motis -> {bool(cp)} {'✅' if cp else '🔴'}")
print(f"  NEGATIVO inexistente         -> {bool(cn)} {'✅' if cn is None else '🔴'}")
if not cp or cn is not None: sys.exit("🔴 ABORTA: controles de canal")

print("\n=== BUSQUEDA de los slugs que la prensa nombra SIN slug (OTAIP, HAIP)")
vistos = {}
for q in BUSQUEDAS_SLUG:
    for it in busca(q):
        s = it["full_name"]
        if s in vistos: continue
        ok, _ = pertenece(s, it.get("description") or "")
        vistos[s] = {"stars": it.get("stargazers_count"), "dominio": ok,
                     "desc": (it.get("description") or "")[:90],
                     "lic_api": (it.get("license") or {}).get("spdx_id"), "consulta": q}
for s, v in sorted(vistos.items(), key=lambda kv: -(kv[1]["stars"] or 0))[:18]:
    print(f"  {'✅' if v['dominio'] else '❌'} {s} [{v['stars']}★] lic_api={v['lic_api']}")
    print(f"     :: {v['desc']}")

print("\n=== VERIFICACION de los candidatos nombrados por las consultas")
res = {}
for slug, origen in CAND.items():
    a = api(slug)
    if not a:
        res[slug] = {"existe": False, "origen": origen,
                     "nota": "API sin items (obligacion 82: no existe o es privado)"}
        print(f"  🔴 {slug}: API sin items")
        continue
    ok, motivo = pertenece(a["full_name"], a.get("desc") or "")
    l = lee(a["full_name"])
    res[slug] = {"existe": True, "origen": origen, **a, "dominio": ok,
                 "LICENCIA_LEIDA": l.get("concesion"), "bytes": l.get("bytes"),
                 "huella": l.get("huella"), "ruta": l.get("ruta"), "sondas": l.get("sondas"),
                 "bajo_guardia": l.get("bajo_guardia")}
    print(f"  {'✅' if ok else '❌ (fuera de dominio)'} {a['full_name']} [{a['stars']}★] "
          f"push={a['pushed']}")
    print(f"     lic_api={a['lic_api']}  ·  LEIDA DE BYTES={l.get('concesion')} "
          f"({l.get('bytes')} B, {l.get('ruta')}, {l.get('sondas')} sondas)")
    print(f"     :: {(a.get('desc') or '')[:95]}")

json.dump({"candidatos": res, "busqueda_de_slug": vistos},
          open("compose/pasada106_canal_resultado.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada106_canal_resultado.json")
