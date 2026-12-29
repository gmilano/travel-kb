#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`115-P1`: SONDA DESNUDA de 10 agujas NUEVAS. Operador IDENTICO al de la 113/114
(108-D2: aquellos se leen, no se reescriben): misma consulta, sort=stars, per_page=30,
misma comprobacion de FORMA (89-D8 de retail).
SOLO FETCH + IMPRESION. Las etiquetas se escriben LEYENDO, aparte (obligacion 135)."""
import json, os, subprocess, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = 30
AGUJAS = ["GTFS","AIXM","FIXM","OCPI","ITxPT","SIRI","ACRIS","ARINC","OAG","TAP TSI"]

ctrl = json.load(open("compose/pasada115_control_operador.json", encoding="utf-8"))
assert ctrl["disjuncion"]["cardinal_interseccion"] == 0, "la disjuncion no esta comprobada"
assert ctrl["control_negativo_114"]["estado"] == "PASA"

def busca(term):
    q = f'"{term}"' if " " in term else term
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={N}"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return {"error": (r.stderr or "")[:300], "fichas": [], "total_count": None}
    try: d = json.loads(r.stdout)
    except Exception as e: return {"error": f"json: {e}", "fichas": [], "total_count": None}
    if not isinstance(d, dict) or "items" not in d:
        return {"error": f"sin items: {str(d)[:120]}", "fichas": [], "total_count": None}
    return {"error": None, "total_count": d.get("total_count"),
            "fichas": [{"slug": it["full_name"], "estrellas": it["stargazers_count"],
                        "lic_api": (it.get("license") or {}).get("spdx_id"),
                        "pushed_at": (it.get("pushed_at") or "")[:10],
                        "desc": (it.get("description") or "")[:160]} for it in d["items"]]}

out = {"agujas": AGUJAS, "por_termino": {}}
for term in AGUJAS:
    r = busca(term); out["por_termino"][term] = r
    print(f"\n{'='*104}\n=== AGUJA `{term}`  largo={len(term)}  total_count={r['total_count']}  "
          f"devueltos={len(r['fichas'])}" + (f"  🔴 ERROR: {r['error']}" if r["error"] else ""))
    for f in r["fichas"]:
        print(f"  {f['slug']:<46} {f['estrellas']:>6}* {str(f['lic_api'] or '-'):<13} "
              f"{f['pushed_at']}  {f['desc'][:80]}")
    time.sleep(2)
json.dump(out, open("compose/pasada115_agujas10_crudo.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
n = sum(len(v["fichas"]) for v in out["por_termino"].values())
err = [t for t,v in out["por_termino"].items() if v["error"]]
print(f"\n=== escrito ({n} fichas, {len(err)} agujas con error: {err})")
