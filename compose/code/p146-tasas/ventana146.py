#!/usr/bin/env python3
"""Pasada 146 - `146-D1`: la naturaleza del numerador NO esta en la linea del numerador.
Re-mide con ventana de PARRAFO. NO se acredita a `146-P1`, que ya salio REFUTADA
con la regla sellada: se publica al lado, que es la leccion de la 144.
"""
import json, re, os
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
D = "compose/code/p146-tasas"
prev = json.load(open(D + "/tasas146.json"))
tasas = prev["P1_detalle"]
OCHO = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md", "agents/trending.md",
        "repos/trending.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
L = {f: open(f, encoding="utf-8").read().split("\n") for f in OCHO}
SLUGW = re.compile(r"\bslugs?\b", re.I)
CELDW = re.compile(r"\bceldas?\b", re.I)

W = 6
out = []
for x in tasas:
    f, i = x["ref"].rsplit(":", 1); i = int(i)
    ven = "\n".join(L[f][max(0, i - 1 - W): i + W])
    s, c = bool(SLUGW.search(ven)), bool(CELDW.search(ven))
    # cual aparece MAS CERCA del numero
    nat = ("SLUG" if s and not c else "CELDA" if c and not s
           else "AMBAS_EN_LA_VENTANA" if s and c else "SIN_SUSTANTIVO")
    out.append({**x, "nat_ventana": nat})

cl = Counter(o["nat_ventana"] for o in out)
cl_linea = Counter(o["naturaleza"] for o in out)
# el par 161/200 es, por `144-P1`, 161 SLUGS y 200 CELDAS: comprobacion directa
pares = Counter()
for o in out:
    pares[(o["den"], o["nat_ventana"])] += 1
res = {"ventana_lineas": W, "n": len(out), "por_ventana": dict(cl), "por_linea": dict(cl_linea),
       "recuperadas": cl_linea.get("SIN_SUSTANTIVO", 0) - cl.get("SIN_SUSTANTIVO", 0),
       "por_denominador_y_naturaleza": {f"{k[0]}|{k[1]}": v for k, v in sorted(pares.items())},
       "detalle": out}
json.dump(res, open(D + "/ventana146.json", "w"), ensure_ascii=False, indent=1)
print(f"=== `146-D1` ventana de parrafo (+-{W} lineas) sobre las MISMAS 24 tasas ===")
print(f"  por LINEA   : {dict(cl_linea)}")
print(f"  por VENTANA : {dict(cl)}")
print(f"  => recuperadas del residuo SIN_SUSTANTIVO: {res['recuperadas']} de {cl_linea.get('SIN_SUSTANTIVO',0)}")
print("\n  por denominador y naturaleza:")
for k, v in res["por_denominador_y_naturaleza"].items():
    print(f"    {k:34} {v}")
