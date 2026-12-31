#!/usr/bin/env python3
"""Pasada 146 - insercion de los ocho bloques, con control de lineas antes/despues.
Los dos trending.md PREPEND en su linea medida; los otros seis APPEND al final.
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
B = "compose/code/p146-tasas/bloques"

APPEND = {
    "agents/top.md": "agents_top.md",
    "repos/foundations.md": "repos_foundations.md",
    "verticals/solutions.md": "verticals_solutions.md",
    "intel/market.md": "intel_market.md",
    "intel/trends.md": "intel_trends.md",
    "compose/patterns.md": "patterns.md",
}
PREPEND = {  # fichero -> (bloque, linea 1-indexada donde debe quedar la nueva cabecera)
    "agents/trending.md": ("agents_trending.md", 17),
    "repos/trending.md": ("repos_trending.md", 16),
}
ctl = []
for f, b in APPEND.items():
    cuerpo = open(f"{B}/{b}", encoding="utf-8").read()
    antes = open(f, encoding="utf-8").read()
    n0 = antes.count("\n") + 1
    nuevo = antes.rstrip("\n") + "\n" + cuerpo.rstrip("\n") + "\n"
    open(f, "w", encoding="utf-8").write(nuevo)
    n1 = nuevo.count("\n") + 1
    ctl.append({"fichero": f, "modo": "APPEND", "lineas_antes": n0, "lineas_despues": n1,
                "ganadas": n1 - n0, "ok": n1 > n0})

for f, (b, linea) in PREPEND.items():
    cuerpo = open(f"{B}/{b}", encoding="utf-8").read().rstrip("\n")
    L = open(f, encoding="utf-8").read().split("\n")
    n0 = len(L)
    # control: la linea destino debe ser HOY la cabecera de la pasada anterior
    destino = L[linea - 1] if len(L) >= linea else ""
    ok_destino = destino.startswith("## 2026-") and "pasada 145" in destino
    nuevas = cuerpo.split("\n") + [""]
    L2 = L[:linea - 1] + nuevas + L[linea - 1:]
    open(f, "w", encoding="utf-8").write("\n".join(L2))
    ctl.append({"fichero": f, "modo": f"PREPEND@{linea}", "lineas_antes": n0,
                "lineas_despues": len(L2), "ganadas": len(L2) - n0,
                "destino_era_la_145": ok_destino, "destino": destino[:80],
                "ok": ok_destino and len(L2) > n0})

json.dump({"controles": ctl}, open("compose/code/p146-tasas/insercion146.json", "w"),
          ensure_ascii=False, indent=1)
print("=== INSERCION pasada 146 ===")
for c in ctl:
    mark = "OK  " if c["ok"] else "🔴FALLA"
    extra = f"  destino={c.get('destino','')[:58]}" if "destino" in c else ""
    print(f"  {mark} {c['fichero']:26} {c['modo']:14} {c['lineas_antes']:6} -> {c['lineas_despues']:6}  (+{c['ganadas']}){extra}")
print(f"\nTODOS OK: {all(c['ok'] for c in ctl)}")
