#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-P7` -- SERIE DE RUIDO. Obligacion 124. CERO RED.
max(serie del ARTEFACTO anterior, maximo LOCAL leido en los ficheros) + 1. NUNCA el campo
de `rotation.json` solo: `travel` lee 23 y el artefacto de la 110 cerro en 50."""
import json, re, glob
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX = re.compile(r'[Ss]erie de ruido\s*#(\d+)')
local = 0; donde = {}
for f in CONT + sorted(glob.glob("compose/predictions_pasada*.md")):
    for m in RX.finditer(open(f, encoding="utf-8").read()):
        v = int(m.group(1)); local = max(local, v)
        donde.setdefault(v, []).append(f)
art = json.load(open("compose/pasada110_ruido_resultado.json", encoding="utf-8"))["serie"]
campo = 23
nuevo = max(art, local) + 1
print(f"=== serie del ARTEFACTO de la 110 : {art}")
print(f"=== maximo LOCAL leido en ficheros: {local}")
print(f"=== campo `travel` de rotation.json: {campo}  "
      f"({max(art,local)-campo} ids POR DEBAJO -- leerlo solo habria re-emitido ids en uso)")
print(f"=== la 111 publica: #{nuevo}")
json.dump({"serie": nuevo, "id_publicado": nuevo, "serie_pasada_anterior": art,
           "maximo_local_leido": local, "campo_rotation_json": campo,
           "ids_por_debajo_del_campo": max(art, local) - campo,
           "regla": "obligacion 124: max(serie del ARTEFACTO anterior, maximo LOCAL leido) + 1, "
                    "nunca el campo de rotation.json",
           "agujas": ["otp","h3","crs","rms","ota","pms","gds","visa","bsp","dtc","mrz","sca","pci","pix"],
           "publicacion_canonica": "agents/trending.md (unica; en intel/trends.md va como referencia cruzada)"},
          open("compose/pasada111_ruido_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada111_ruido_resultado.json")
