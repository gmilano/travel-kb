#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controles del canal de la pasada 111 (travel) + verificacion de los CANDIDATOS de las
consultas globales. CON RED.

Controles heredados que se RE-EJECUTAN (obligacion 114: las sondas no se predicen, se ejecutan):
  `110-D7`: `repo:<slug-inexistente>` NO devuelve cero resultados: devuelve HTTP 422. El control
            negativo debe ser una consulta VALIDA con total_count = 0.
  `108-D6`: `curl https://github.com/<slug>` es 403 universal. Canal = `gh api search/repositories`.
  `89-D8` : un error de la API no se cuenta como dato.
"""
import json, subprocess, sys

def api(q, per_page=30):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f",f"per_page={per_page}"], capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        return None, f"rc={p.returncode} {p.stderr.strip()[:200]}"
    try:
        return json.loads(p.stdout), None
    except Exception as e:
        return None, f"json: {e}"

print("=== (0) CONTROLES DEL CANAL (ninguna cifra se lee antes de que pasen)")
d, e = api("repo:torvalds/linux", 1)
pos_ok = bool(d and d.get("items"))
print(f"  {'OK ' if pos_ok else 'MAL'} POSITIVO  repo:torvalds/linux -> items={len(d.get('items',[])) if d else None} {e or ''}")
d0, e0 = api("qzxjvkwpnbrtmldghf-no-existe-111", 1)
neg_ok = bool(d0 is not None and d0.get("total_count") == 0)
print(f"  {'OK ' if neg_ok else 'MAL'} NEGATIVO  consulta valida sin resultados -> total_count={d0.get('total_count') if d0 else None} {e0 or ''}")
d422, e422 = api("repo:gmilano/no-existe-xyz-111", 1)
print(f"  ..  DECLARADO repo:<inexistente> -> {e422 or ('total_count=' + str(d422.get('total_count')))} (es ERROR, no dato)")
if not (pos_ok and neg_ok):
    sys.exit("ABORTA: el canal no pasa sus controles")

# ---- CANDIDATOS de las 4 consultas GLOBALES obligadas (`111-P6b`) --------------------------
CAND = ["zero-to-mastery/travel-guide", "alibaba-flyai/flyai-skill",
        "michaelpersonal/trip-optimizer", "Trunks820/Yuntu",
        "RajveerSingh-24/ai_travel_agent", "pydevcasts/travelai",
        "Significant-Gravitas/AutoGPT", "browser-use/browser-use"]
print(f"\n=== (1) CANDIDATOS de las consultas GLOBALES: {len(CAND)}")
out = []
for slug in CAND:
    d, e = api(f"repo:{slug}", 1)
    if d is None:
        out.append({"slug": slug, "vive": None, "error": e})
        print(f"  ??  {slug:<40} ERROR DE LA API -> NO se cuenta como dato: {e}")
        continue
    it = d.get("items") or []
    if not it:
        out.append({"slug": slug, "vive": False})
        print(f"  NO  {slug:<40} FANTASMA (consulta valida, total_count={d.get('total_count')})")
        continue
    r = it[0]
    out.append({"slug": r["full_name"], "vive": True, "estrellas": r["stargazers_count"],
                "pushed_at": r["pushed_at"], "licencia_api": (r.get("license") or {}).get("spdx_id"),
                "desc": r.get("description") or "", "pedido_como": slug})
    print(f"  SI  {r['full_name']:<40} {r['stargazers_count']:>7}* push={r['pushed_at'][:10]} "
          f"lic_api={(r.get('license') or {}).get('spdx_id')}")
json.dump({"controles": {"positivo": pos_ok, "negativo_valido": neg_ok,
                         "repo_inexistente_es_error": e422 is not None},
           "candidatos": out},
          open("compose/pasada111_canal_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
vivos = [c for c in out if c.get("vive")]
print(f"\n  vivos={len(vivos)}  fantasmas={sum(1 for c in out if c.get('vive') is False)}  "
      f"errores={sum(1 for c in out if c.get('vive') is None)}")
print("  escrito compose/pasada111_canal_resultado.json")
