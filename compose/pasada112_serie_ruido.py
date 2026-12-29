#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Obligacion 124: el id de ruido sale de max(serie del ARTEFACTO anterior, maximo LOCAL LEIDO en
los ficheros) + 1 -- NUNCA del campo de `rotation.json`. CERO RED."""
import json, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
prev = json.load(open("compose/pasada111_ruido_resultado.json", encoding="utf-8"))["serie"]
local = 0
for f in ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
          "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]:
    for m in re.finditer(r'[Ss]erie de ruido #(\d+)', open(f, encoding="utf-8").read()):
        local = max(local, int(m.group(1)))
pub = max(prev, local) + 1 if max(prev, local) + 1 > local else local
CAMPO = 23
print(f"=== serie del ARTEFACTO de la 111: {prev} · maximo LOCAL leido: {local} · campo rotation.json: {CAMPO}")
print(f"=== la 112 publica #{max(prev, local)} + 1 = #{max(prev,local)+1}  ({max(prev,local)+1-CAMPO} ids por "
      f"encima del campo, que leerlo solo habria re-emitido)")
json.dump({"serie": max(prev, local) + 1, "id_publicado": max(prev, local) + 1,
           "serie_pasada_anterior": prev, "maximo_local_leido": local,
           "campo_rotation_json": CAMPO, "ids_por_debajo_del_campo": max(prev, local) + 1 - CAMPO,
           "regla": "obligacion 124: max(serie del ARTEFACTO anterior, maximo LOCAL leido) + 1",
           "agujas": ["availability","inventory distribution","credential","wallet","ledger","refund",
                      "tile","spatial","bcbp","pkpass","emrtd"],
           "publicacion_canonica": "agents/trending.md (unica; en intel/trends.md va como referencia cruzada)"},
          open("compose/pasada112_ruido_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
