#!/usr/bin/env python3
"""Pasada 146 - `146-D2`: las 24 «tasas» no eran tasas. Criba con DOS puertas que
el instrumento original no tenia: (a) cordura aritmetica 0<=pct<=100,
(b) contexto de licencia en la propia linea. CERO RED.
"""
import json, re, os
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
D = "compose/code/p146-tasas"
t = json.load(open(D + "/tasas146.json"))["P1_detalle"]
OCHO = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md", "agents/trending.md",
        "repos/trending.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
L = {f: open(f, encoding="utf-8").read().split("\n") for f in OCHO}

LIC = re.compile(r"licen[cs]|concesi[oó]n|ausencia|SPDX|MIT|Apache|GPL|insignia|badge", re.I)
# contaminantes NOMBRADOS, no una clase residual (leccion de retail 89)
CONTAM = {
    "escala_de_mapa": re.compile(r"escala", re.I),
    "cubo_de_estrellas": re.compile(r"★|estrellas?\b", re.I),
    "bytes": re.compile(r"\bB\b|bytes", re.I),
    "ciudades": re.compile(r"ciudad|comuni|council", re.I),
}
filas = []
for x in t:
    f, i = x["ref"].rsplit(":", 1); i = int(i)
    linea = L[f][i - 1]
    try:
        num = float(x["num"].replace(".", "")); den = float(x["den"].replace(".", "").rstrip("."))
    except ValueError:
        num = den = 0.0
    pct = (100.0 * num / den) if den else None
    cordura = pct is not None and 0 <= pct <= 100
    ctx = bool(LIC.search(linea))
    cont = [k for k, rx in CONTAM.items() if rx.search(linea)]
    filas.append({"ref": x["ref"], "num": x["num"], "den": x["den"], "pct": None if pct is None else round(pct, 1),
                  "pasa_cordura": cordura, "contexto_licencia": ctx, "contaminantes": cont,
                  "sobrevive": cordura and ctx and not cont, "texto": linea.strip()[:200]})

sob = [f for f in filas if f["sobrevive"]]
out = {"n_entrada": len(filas), "falla_cordura": sum(1 for f in filas if not f["pasa_cordura"]),
       "sin_contexto_licencia": sum(1 for f in filas if not f["contexto_licencia"]),
       "con_contaminante": sum(1 for f in filas if f["contaminantes"]),
       "contaminantes_por_tipo": dict(Counter(c for f in filas for c in f["contaminantes"])),
       "sobreviven": len(sob), "supervivientes": sob, "todas": filas}
json.dump(out, open(D + "/cribado146.json", "w"), ensure_ascii=False, indent=1)
print("=== `146-D2` CRIBA de las 24 «tasas» ===")
print(f"  entrada                                : {out['n_entrada']}")
print(f"  🔴 fallan cordura aritmetica (>100 %)  : {out['falla_cordura']}")
print(f"  🔴 sin contexto de licencia en la linea: {out['sin_contexto_licencia']}")
print(f"  🔴 con contaminante NOMBRADO           : {out['con_contaminante']}  {out['contaminantes_por_tipo']}")
print(f"  ✅ SOBREVIVEN como tasa de licencia    : {out['sobreviven']}")
print()
for f in sob:
    print(f"   {f['ref']:28} {f['num']}/{f['den']} = {f['pct']}%")
    print(f"      {f['texto'][:150]}")
