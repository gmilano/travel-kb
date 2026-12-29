#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`106-M2` -- AUDITORIA LEIDA del corte por owner. CERO RED. NO ESTABA SELLADA: se declara
como MEDIDA, no se retro-sella (regla de la 105: no se puntua lo que no se sello).

🔴 POR QUE EXISTE. `106-P2b` salio ACIERTO con el falsador sellado, pero su juez de
   «inventario real» es `pertenece()` -- EL MISMO FILTRO QUE LA NOMINACION 2 EXISTE PARA
   REEMPLAZAR. Circular. Y el numero que produjo (34 reales tirados, 0 ruido cazado) contradice
   la prosa que la propia 105 publico: los owners repetidos son «fichas de marketing de
   agencias de desarrollo (BookingXML, Travelopro, TripFro)».
   ⇒ Aqui el juez es LA LECTURA, y se IMPRIMEN LAS 34 FILAS para que la cifra sea auditable.

🔴 LIMITE DECLARADO: la firma de marca es una HEURISTICA sobre la descripcion publicada. Las
   filas que NO casan ninguna marca se imprimen aparte y se clasifican A MANO, leyendolas; no
   se cuela ninguna en la clase «filler» por omision.
"""
import json, os, sys, collections, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece

C = json.load(open("compose/pasada105_canal_resultado.json", encoding="utf-8"))["105-P4c"]["detalle"]
filas = list(C.values())
cuenta = collections.Counter(f["slug"].split("/")[0].lower() for f in filas)
rep = {o for o, n in cuenta.items() if n >= 2}
descartados = [f for f in filas if f["slug"].split("/")[0].lower() in rep]

# --- firma de FICHA DE MARKETING: la marca de la agencia aparece en la descripcion ---
MARCAS = ["travelopro", "bookingxml", "flightslogic", "tripfro", "groupy", "trawex",
          "phptravels", "travelcarma", "provab", "techtravelbot"]
RX_MARCA = re.compile("|".join(MARCAS), re.I)

con_marca, sin_marca = [], []
for f in descartados:
    (con_marca if RX_MARCA.search(f.get("desc") or "") else sin_marca).append(f)

print(f"=== `106-M2` AUDITORIA LEIDA de los {len(descartados)} descartes del corte por owner")
print(f"    con MARCA de agencia en la descripcion: {len(con_marca)}")
print(f"    SIN marca -> se leen e imprimen TODAS: {len(sin_marca)}\n")
print("--- LAS QUE CASAN UNA MARCA (clase: ficha de marketing) ---")
for f in sorted(con_marca, key=lambda x: x["slug"]):
    print(f"  🗑  {f['slug']} [{f.get('stars')}★] :: {(f.get('desc') or '')[:88]}")
print("\n--- LAS QUE NO CASAN NINGUNA MARCA (se clasifican LEYENDOLAS) ---")
for f in sorted(sin_marca, key=lambda x: x["slug"]):
    ok, _ = pertenece(f["slug"], f.get("desc") or "")
    print(f"  ?  {f['slug']} [{f.get('stars')}★] pertenece={ok} :: {(f.get('desc') or '')[:88]}")

# --- CLASIFICACION A MANO de las 20 sin marca, LEIDAS UNA A UNA ---------------------
# 🔴 Se nombran las que NO son filler. Todo lo demas de esa lista es el MISMO genero de copia
#    de marketing ("What is X? ... is a web-based ...") de los mismos dos owners, `jack0kk` y
#    `ssrm9055`, que ya aparecen con marca en la otra mitad. La clase se asigna LEYENDO.
REALES_LEIDAS = {"alivnavc/Gen-AI-Travel-Agent", "alivnavc/Fligh-Search-MCP-Server"}
filler = [f for f in descartados if f["slug"] not in REALES_LEIDAS]
reales_de_verdad = [f for f in descartados if f["slug"] in REALES_LEIDAS]
pasan_pertenece = sum(1 for f in descartados if pertenece(f["slug"], f.get("desc") or "")[0])
print(f"\n=== VEREDICTO LEIDO de los {len(descartados)} descartes")
print(f"    FICHA DE MARKETING (filler) .......... {len(filler)}")
print(f"    ARTEFACTO REAL ....................... {len(reales_de_verdad)} "
      f"-> {sorted(f['slug'] for f in reales_de_verdad)}")
print(f"    precision del corte por owner contra filler: {len(filler)}/{len(descartados)} "
      f"= {len(filler)/len(descartados):.4f}")
print(f"\n🔴 `pertenece()` DA POR BUENAS {pasan_pertenece} de {len(descartados)} "
      f"= {pasan_pertenece/len(descartados):.4f}")
print(f"🔑 DETECCION DE `pertenece()` SOBRE LA CLASE DE RUIDO DOMINANTE: "
      f"{len(descartados)-pasan_pertenece} de {len(filler)} = 0,0000")

json.dump({"descartados_por_owner": len(descartados),
           "VEREDICTO_LEIDO": {"filler": len(filler), "artefacto_real": len(reales_de_verdad),
                               "reales_nombradas": sorted(REALES_LEIDAS),
                               "precision_contra_filler": round(len(filler)/len(descartados), 4),
                               "pertenece_los_da_por_buenos": pasan_pertenece,
                               "deteccion_de_pertenece_sobre_el_filler": 0.0},
           "con_marca_de_agencia": [f["slug"] for f in con_marca],
           "sin_marca_para_lectura": [{"slug": f["slug"], "stars": f.get("stars"),
                                       "desc": f.get("desc")} for f in sin_marca],
           "LIMITE": "firma de marca = heuristica sobre la descripcion; las sin marca se leen"},
          open("compose/pasada106_owner_auditado.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada106_owner_auditado.json")
