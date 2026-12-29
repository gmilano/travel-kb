#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`114-P1`: SONDA DESNUDA de 10 artefactos/programas del vertical NUNCA SONDEADOS.
Operador IDENTICO al de `pasada113_agujas12.py` (108-D2: aquel se lee, no se reescribe):
misma consulta, mismo sort=stars, mismo per_page=30, misma comprobacion de FORMA.
SOLO FETCH + IMPRESION. Las etiquetas las escribe una persona LEYENDO, aparte (obligacion 135).

🔴 PRIMERO la comprobacion de DISJUNCION con las 40 agujas ya sondeadas (110+111+112+113),
   con el cardinal de la interseccion IMPRESO antes de descargar nada (obligacion 138 + 141).
"""
import json, os, subprocess, time, sys, unicodedata
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
N = 30

AGUJAS = ["ONE Record", "DATEX", "IFOPT", "HAFAS", "ATPCO",
          "AIDX", "TOMP", "HTNG", "MDS", "VDV"]

# --- DISJUNCION: las agujas pasadas se RE-DERIVAN de los artefactos, no se teclean (116) ---
pasadas, procedencia = set(), {}
for f, clave in [("compose/pasada110_ruido_resultado.json", "agujas"),
                 ("compose/pasada111_ruido_resultado.json", "agujas"),
                 ("compose/pasada112_ruido_resultado.json", "agujas")]:
    for a in json.load(open(f, encoding="utf-8"))[clave]:
        pasadas.add(a.lower()); procedencia.setdefault(a.lower(), f)
for a in json.load(open("compose/pasada113_agujas12_crudo.json", encoding="utf-8"))["por_termino"]:
    pasadas.add(a.lower()); procedencia.setdefault(a.lower(), "compose/pasada113_agujas12_crudo.json")

inter = sorted({a.lower() for a in AGUJAS} & pasadas)
print("=" * 104)
print(f"DISJUNCION (obligacion 138 + mitad barata de la 140), comprobada ANTES de descargar nada:")
print(f"  agujas ya sondeadas, RE-DERIVADAS de 4 artefactos : {len(pasadas)}")
print(f"  agujas nuevas de esta pasada                      : {len(AGUJAS)}")
print(f"  CARDINAL DE LA INTERSECCION                       : {len(inter)}  {inter if inter else '(vacia)'}")
# obligacion 141: no basta el cardinal, se imprime el conjunto leido y de donde sale cada elemento
print(f"  conjunto leido: {sorted(pasadas)}")
print(f"  🔴 VDS (113, Visible Digital Seal de la OACI) y VDV (consorcio aleman) son agujas DISTINTAS: "
      f"'vds' in pasadas = {'vds' in pasadas} / 'vdv' in pasadas = {'vdv' in pasadas}")
if inter:
    print(f"  🔴 SOLAPE: esas agujas salen del denominador ANTES de medir, no despues.")
    AGUJAS = [a for a in AGUJAS if a.lower() not in inter]
print("=" * 104)

def busca(term):
    q = f'"{term}"' if " " in term else term
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={N}"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return {"error": (r.stderr or "")[:300], "fichas": [], "total_count": None}
    try: d = json.loads(r.stdout)
    except Exception as e: return {"error": f"json: {e}", "fichas": [], "total_count": None}
    if not isinstance(d, dict) or "items" not in d:          # `89-D8` de retail: FORMA
        return {"error": f"sin items: {str(d)[:120]}", "fichas": [], "total_count": None}
    return {"error": None, "total_count": d.get("total_count"),
            "fichas": [{"slug": it["full_name"], "estrellas": it["stargazers_count"],
                        "lic_api": (it.get("license") or {}).get("spdx_id"),
                        "pushed_at": (it.get("pushed_at") or "")[:10],
                        "desc": (it.get("description") or "")[:150]} for it in d["items"]]}

out = {"agujas": AGUJAS, "disjuncion": {"cardinal_interseccion": len(inter),
       "agujas_pasadas_releidas": len(pasadas), "interseccion": inter}, "por_termino": {}}
for term in AGUJAS:
    r = busca(term); out["por_termino"][term] = r
    print(f"\n{'='*104}\n=== AGUJA `{term}`  largo={len(term)}  total_count={r['total_count']}  "
          f"devueltos={len(r['fichas'])}" + (f"  🔴 ERROR: {r['error']}" if r["error"] else ""))
    for f in r["fichas"]:
        print(f"  {f['slug']:<48} {f['estrellas']:>7}* {str(f['lic_api'] or '-'):<14} "
              f"{f['pushed_at']}  {f['desc'][:84]}")
    time.sleep(2)
json.dump(out, open("compose/pasada114_agujas10_crudo.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
n = sum(len(v["fichas"]) for v in out["por_termino"].values())
err = [t for t,v in out["por_termino"].items() if v["error"]]
print(f"\n=== escrito compose/pasada114_agujas10_crudo.json ({n} fichas, {len(err)} agujas con error: {err})")
