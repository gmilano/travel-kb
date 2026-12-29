#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`112-P3` + `112-P2c`: SONDA DESNUDA de los 8 terminos-PALABRA y de las 3 agujas del estrato
de documento. SOLO FETCH + IMPRESION. Ningun veredicto, ninguna etiqueta: las etiquetas las
escribe una persona LEYENDO (obligacion 135) en un fichero aparte.

🔴 `111-D1`: NADA de `| head -N` sobre el productor -- se redirige a fichero y se lee el fichero.
🔴 `110-D7`: `repo:<slug>` inexistente devuelve HTTP 422, no cero; aqui no se usa `repo:`.
🔴 El campo `license` de la API es ASERCION DE TERCERO (`Patron 166`): se guarda y NO se publica
   como concesion. La concesion se lee del fichero, en otro instrumento.
"""
import json, os, subprocess, sys, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

P3 = ["availability", "inventory distribution", "credential", "wallet", "ledger", "refund",
      "tile", "spatial"]                                    # 8, sellados
P2C = ["bcbp", "pkpass", "emrtd"]                            # estrato de documento, aguja TERCERA
N = 30

def busca(term):
    q = f'"{term}"' if " " in term else term
    cmd = ["gh", "api", "-X", "GET", "search/repositories",
           "-f", f"q={q}", "-f", "sort=stars", "-f", "order=desc", "-f", f"per_page={N}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return {"error": (r.stderr or "")[:300], "fichas": [], "total_count": None}
    try:
        d = json.loads(r.stdout)
    except Exception as e:
        return {"error": f"json: {e}", "fichas": [], "total_count": None}
    if "items" not in d:
        return {"error": f"sin items: {list(d)[:6]}", "fichas": [], "total_count": d.get("total_count")}
    fichas = [{"slug": it["full_name"], "estrellas": it["stargazers_count"],
               "lic_api": (it.get("license") or {}).get("spdx_id"),
               "pushed_at": (it.get("pushed_at") or "")[:10],
               "desc": (it.get("description") or "")[:150]} for it in d["items"]]
    return {"error": None, "fichas": fichas, "total_count": d.get("total_count")}

out = {"agujas_112-P3": P3, "agujas_112-P2c": P2C, "por_termino": {}}
for term in P3 + P2C:
    r = busca(term); out["por_termino"][term] = r
    print(f"\n{'='*100}\n=== AGUJA `{term}`  total_count={r['total_count']}  devueltos={len(r['fichas'])}"
          + (f"  🔴 ERROR: {r['error']}" if r["error"] else ""))
    for f in r["fichas"]:
        print(f"  {f['slug']:<46} {f['estrellas']:>7}* {str(f['lic_api'] or '-'):<14} {f['pushed_at']}  {f['desc'][:88]}")
    time.sleep(2)
json.dump(out, open("compose/pasada112_agujas8_crudo.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n=== escrito compose/pasada112_agujas8_crudo.json "
      f"({sum(len(v['fichas']) for v in out['por_termino'].values())} fichas)")
