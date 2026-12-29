#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PASO 1 del procedimiento sellado de `108-P1`: extraer el ORO A CIEGAS.
🔴 Se descartan EN CODIGO los campos `motivo` y la pertenencia a `si`/`no`, que son
   la salida de `pertenece()` -- el instrumento que se va a JUZGAR (obligacion 135).
Se imprime SOLO (slug, desc, estrellas), barajado con semilla fija para que el orden
no reconstruya el reparto original.
"""
import json, os, random
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = json.load(open("compose/pasada107_ruido_resultado.json", encoding="utf-8"))
filas = []
for s in d["sondas"]:
    if s["aguja"] == "Business Source License": continue   # no es aguja de dominio
    for r in s.get("si", []) + s.get("no", []):
        filas.append({"slug": r["slug"], "estrellas": r["estrellas"], "desc": r["desc"]})
assert len(filas) == 58, f"denominador re-derivado = {len(filas)}, se esperaban 58 (obligacion 116)"
random.Random(108).shuffle(filas)
json.dump(filas, open("compose/pasada108_oro_ciego.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"=== denominador RE-DERIVADO: {len(filas)} (sellado: 58) ✅")
for i, f in enumerate(filas, 1):
    print(f"{i:3d}. {f['slug']} [{f['estrellas']}★]")
    print(f"     :: {f['desc'][:185]}")
