#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-P4a` -- NOMINACION 4 de la 110: todo denominador de CORPUS con su SHA. CERO RED.
`Patron 174`: un denominador de corpus CADUCA en el commit de contenido de su propia pasada,
asi que publicarlo con la etiqueta `HEAD` o sin etiqueta lo vuelve no reproducible.
"""
import json, re
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
# un "denominador de corpus" en prosa: una cifra sobre el PROPIO repositorio (filas, celdas,
# slugs, ficheros, repos de la KB), no una cifra de mercado.
RX = re.compile(r'(?P<ctx>[^\n]{0,110}?)\b(?P<n>\d{1,3}(?:[.,]\d{3})*|\d+)\s*'
                r'(?P<unidad>filas?|celdas?|slugs?|repositorios? de (?:esta|la) KB|'
                r'ficheros? de contenido|pares|tablas?)\b', re.I)
RX_SHA   = re.compile(r'\b[0-9a-f]{7,40}\b')
RX_HEAD  = re.compile(r'\bHEAD\b')
RX_FECHA = re.compile(r'\b20\d\d-\d\d-\d\d\b')
RX_PASADA= re.compile(r'\bpasada\s+\d{2,3}\b', re.I)

filas = []
for f in CONT:
    for i, linea in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
        for m in RX.finditer(linea):
            ventana = linea
            filas.append({"fichero": f, "linea": i, "cifra": m.group("n"),
                          "unidad": m.group("unidad").lower(),
                          "con_sha": bool(RX_SHA.search(ventana)),
                          "con_HEAD": bool(RX_HEAD.search(ventana)),
                          "con_fecha": bool(RX_FECHA.search(ventana)),
                          "con_pasada": bool(RX_PASADA.search(ventana)),
                          "texto": linea.strip()[:150]})
n = len(filas)
con_sha   = [x for x in filas if x["con_sha"]]
con_head  = [x for x in filas if x["con_HEAD"] and not x["con_sha"]]
sin_nada  = [x for x in filas if not (x["con_sha"] or x["con_fecha"] or x["con_pasada"])]
sin_ancla = [x for x in filas if not (x["con_sha"] or x["con_fecha"])]
print(f"=== denominadores de corpus hallados en los 8 ficheros: {n}")
print(f"    con SHA:                       {len(con_sha):>4}  ({len(con_sha)/n:.1%})")
print(f"    con etiqueta HEAD y sin SHA:   {len(con_head):>4}")
print(f"    sin SHA y sin FECHA:           {len(sin_ancla):>4}  ({len(sin_ancla)/n:.1%})")
print(f"    sin SHA, sin fecha, sin pasada:{len(sin_nada):>4}  ({len(sin_nada)/n:.1%})")
p4a = len(sin_ancla) > n/2
print(f"\n=== `111-P4a` (mas de la mitad sin SHA ni fecha): MEDIDO {len(sin_ancla)}/{n} = "
      f"{len(sin_ancla)/n:.1%}  => {'ACIERTO' if p4a else 'REFUTADA'}")
por_fichero = {}
for x in filas:
    d = por_fichero.setdefault(x["fichero"], {"total":0,"sin_ancla":0})
    d["total"] += 1; d["sin_ancla"] += (not (x["con_sha"] or x["con_fecha"]))
print(f"\n    por fichero:")
for f, d in sorted(por_fichero.items(), key=lambda x: -x[1]["sin_ancla"]):
    print(f"      {f:<26} {d['sin_ancla']:>4} sin ancla de {d['total']:>4}")
print(f"\n    muestra de 8 sin ancla:")
for x in sin_ancla[:8]:
    print(f"      {x['fichero']}:{x['linea']}  [{x['cifra']} {x['unidad']}]  {x['texto'][:92]}")
json.dump({"denominador": n, "con_sha": len(con_sha), "con_HEAD_sin_sha": len(con_head),
           "sin_sha_ni_fecha": len(sin_ancla), "sin_ancla_alguna": len(sin_nada),
           "por_fichero": por_fichero,
           "111-P4a": {"medido": len(sin_ancla), "de": n, "tasa": len(sin_ancla)/n,
                       "bar": "> 50 %", "veredicto": "ACIERTO" if p4a else "REFUTADA"},
           "filas": filas},
          open("compose/pasada111_denominadores.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada111_denominadores.json")
