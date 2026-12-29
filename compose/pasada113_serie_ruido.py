#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Obligacion 124 + `112-D6`: el id de ruido sale de max(serie del ARTEFACTO anterior, maximo
LOCAL LEIDO EN LOS FICHEROS **ANTES DE ESCRIBIR**) + 1 -- nunca del campo de `rotation.json`,
y nunca corrido despues del contenido (leeria su propia publicacion). CERO RED."""
import json, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
prev = json.load(open("compose/pasada112_ruido_resultado.json", encoding="utf-8"))["serie"]
local = 0
for f in CONT:
    for m in re.finditer(r'[Ss]erie de ruido #(\d+)', open(f, encoding="utf-8").read()):
        local = max(local, int(m.group(1)))
CAMPO = 23
pub = max(prev, local) + 1
print(f"=== serie del ARTEFACTO de la 112: {prev} · maximo LOCAL leido ANTES de escribir: {local} "
      f"· campo rotation.json: {CAMPO}")
print(f"=== la 113 publica #{pub} = max({prev},{local})+1  ({pub-CAMPO} ids por encima del campo, "
      f"que leerlo solo habria re-emitido)")
json.dump({"serie": pub, "id_publicado": pub, "serie_pasada_anterior": prev,
  "maximo_local_leido_ANTES_de_escribir": local, "campo_rotation_json": CAMPO,
  "ids_por_encima_del_campo": pub - CAMPO,
  "regla": f"obligacion 124 + 112-D6: max({prev},{local})+1 = {pub}, medido ANTES de escribir contenido",
  "publicacion_canonica": "agents/trending.md (unica; en los demas ficheros va sin negrita, como referencia cruzada)"},
 open("compose/pasada113_ruido_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
