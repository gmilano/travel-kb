#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`113-P1`: SONDA DESNUDA de los 12 artefactos/programas con nombre propio del vertical.
SOLO FETCH + IMPRESION. Ningun veredicto, ninguna etiqueta: las etiquetas las escribe una
persona LEYENDO (obligacion 135), en un fichero aparte.

🔴 `111-D1`: NADA de `| head -N` sobre el productor -- se redirige a fichero y se lee el fichero.
🔴 `110-D7`: `repo:<slug>` inexistente devuelve HTTP 422, no cero; aqui no se usa `repo:`.
🔴 `Patron 166`: el campo `license` de la API es ASERCION DE TERCERO: se guarda y NO se publica
   como concesion. La concesion se lee del FICHERO, en otro instrumento.
🔴 `89-D8` de retail: un error de la API no es un exito. Se comprueba la FORMA de la respuesta.
"""
import json, os, subprocess, time
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CTRL = json.load(open("compose/pasada113_control_operador.json", encoding="utf-8"))
LIMPIAS = CTRL["mitad_barata_112-D4"]["limpias"]
CONTAMINADAS = CTRL["mitad_barata_112-D4"]["contaminadas"]
N = 30

def busca(term):
    q = f'"{term}"' if " " in term else term
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
                        "-f","sort=stars","-f","order=desc","-f",f"per_page={N}"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return {"error": (r.stderr or "")[:300], "fichas": [], "total_count": None}
    try: d = json.loads(r.stdout)
    except Exception as e: return {"error": f"json: {e}", "fichas": [], "total_count": None}
    if not isinstance(d, dict) or "items" not in d:          # `89-D8`: comprobacion de FORMA
        return {"error": f"sin items: {str(d)[:120]}", "fichas": [], "total_count": None}
    return {"error": None, "total_count": d.get("total_count"),
            "fichas": [{"slug": it["full_name"], "estrellas": it["stargazers_count"],
                        "lic_api": (it.get("license") or {}).get("spdx_id"),
                        "pushed_at": (it.get("pushed_at") or "")[:10],
                        "desc": (it.get("description") or "")[:150]} for it in d["items"]]}

out = {"limpias": LIMPIAS, "contaminadas_fuera_del_denominador": CONTAMINADAS, "por_termino": {}}
for term in LIMPIAS + CONTAMINADAS:
    r = busca(term); out["por_termino"][term] = r
    marca = "LIMPIA" if term in LIMPIAS else "CONTAMINADA (sombra, no puntua)"
    print(f"\n{'='*104}\n=== AGUJA `{term}` [{marca}]  total_count={r['total_count']}  "
          f"devueltos={len(r['fichas'])}" + (f"  🔴 ERROR: {r['error']}" if r["error"] else ""))
    for f in r["fichas"]:
        print(f"  {f['slug']:<48} {f['estrellas']:>7}* {str(f['lic_api'] or '-'):<14} "
              f"{f['pushed_at']}  {f['desc'][:84]}")
    time.sleep(2)
json.dump(out, open("compose/pasada113_agujas12_crudo.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
n = sum(len(v["fichas"]) for v in out["por_termino"].values())
err = [t for t,v in out["por_termino"].items() if v["error"]]
print(f"\n=== escrito compose/pasada113_agujas12_crudo.json ({n} fichas, {len(err)} agujas con error: {err})")
