#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nominacion 5 de la 104 -- pasada 105 (travel). CERO RED.

EL DICCIONARIO DE ANTI-DOMINIO CONTRA UN BARRIDO DEL QUE NO SE EXTRAJO.
`104-P2a` midio generalizacion CERO del anti-dominio CJK por estar ajustado a su
conjunto. Aqui se corre `ANTI` (6 clases de `pasada103_antidominio.py`) sobre los
45 items de ARTEFACTO de la 104, que `105-M6` comprobo DISJUNTOS del oro
(positiva 53 / negativa 112) por obligacion 130.
"""
import json, os, sys, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import _hay, ANTI, ANTI_PLANA, pertenece

d = json.load(open("compose/pasada104_dataset_resultado.json", encoding="utf-8"))
items = d["104-P5c"]["detalle"]
print(f"=== conjunto: los {len(items)} de ARTEFACTO de la 104 (FUERA DE MUESTRA, 105-M6)")

FP_NOMBRADOS = ["josazar/skill-endless-scene", "thirdwatch-dev/scraping-skills",
                "siliconhiker/vlog-autocut"]
for s in FP_NOMBRADOS:
    print(f"    falso positivo nombrado por la 104 presente en el conjunto: {s} -> {s in items}")

cazados, rep = {}, collections.Counter()
for slug, v in items.items():
    txt = slug.replace("-"," ").replace("_"," ").replace("/"," ") + " " + (v.get("desc") or "")
    hits = _hay(ANTI_PLANA, txt)
    if hits:
        clases = sorted({k for k, w in ANTI.items() if _hay(w, txt)})
        cazados[slug] = {"palabras": hits[:5], "clases": clases, "desc": (v.get("desc") or "")[:90]}
        for c in clases: rep[c] += 1

print(f"\n=== `105-P5b` bar: ANTI caza <= 2 de los {len(items)} (generalizacion fuera de muestra)")
print(f"    MEDIDO: {len(cazados)}")
print(f"    reparto por clase (obligacion 118): {dict(rep)} suma={sum(rep.values())}")
for s, v in cazados.items():
    print(f"    ⛔ {s} clases={v['clases']} palabras={v['palabras']}")
    print(f"       :: {v['desc']}")
P5b = "ACIERTO" if len(cazados) <= 2 else "REFUTADA"
print(f"    => `105-P5b` {P5b}")

n_fp = sum(1 for s in FP_NOMBRADOS if s in cazados)
P5a = "ACIERTO" if n_fp == 0 else "REFUTADA"
print(f"\n=== `105-P5a` bar: 0 de los 3 falsos positivos nombrados  ·  MEDIDO: {n_fp}  => {P5a}")
print("    ⚠️ VACIO INCONDICIONAL, declarado en el sello: las tres clases reales")
print("       (escena 3D, scraping generico, montaje de video) NO estan en ANTI y se ve leyendo el fichero.")

# --- lo que SI haria falta: que clases nuevas pide este conjunto -----------------
rechaza_pertenece = {}
for slug, v in items.items():
    ok, motivo = pertenece(slug, v.get("desc") or "")
    if not ok: rechaza_pertenece[slug] = motivo
print(f"\n=== DATO DE ENCUADRE: de los {len(items)}, `pertenece()` RECHAZA {len(rechaza_pertenece)}")
print(f"    (la 104 publico que los 3 falsos positivos PASARON el filtro; esto mide el resto)")

json.dump({"denominador": len(items), "cazados_por_ANTI": cazados, "reparto": dict(rep),
           "105-P5a": {"bar": "0 de 3", "medido": n_fp, "estado": P5a, "marca": "VACIO incondicional"},
           "105-P5b": {"bar": "<= 2", "medido": len(cazados), "estado": P5b},
           "rechazados_por_pertenece": len(rechaza_pertenece)},
          open("compose/pasada105_anti_fuera_de_muestra.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_anti_fuera_de_muestra.json")
