#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido -- pasada 110 (travel). OBLIGACION 124: el id sale del ARTEFACTO anterior,
NUNCA del campo `travel` de `rotation.json`.
Regla medida seis veces en esta flota: publicar desde max(campo, maximo LOCAL LEIDO) + 1.
"""
import os, re, json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
prev = json.load(open("compose/pasada109_ruido_resultado.json", encoding="utf-8"))
serie_art = prev["serie"]
# maximo LOCAL realmente publicado en los ficheros (la trampa medida en gaming/media/retail)
vistos = set()
for f in CONT:
    for m in re.finditer(r'Serie de ruido #(\d+)', open(f, encoding="utf-8").read()):
        vistos.add(int(m.group(1)))
max_local = max(vistos) if vistos else 0
campo = 23   # campo `travel` de rotation.json, LEIDO y NO USADO
nuevo = max(serie_art, max_local) + 1
print(f"=== OBLIGACION 124")
print(f"    `serie` del artefacto de la 109      : {serie_art}")
print(f"    maximo LEIDO en los 8 ficheros       : {max_local}  (ids vistos: {len(vistos)})")
print(f"    campo `travel` de rotation.json      : {campo}  🔴 LEIDO Y NO USADO "
      f"({max(serie_art, max_local) - campo} ids por debajo)")
print(f"    => la 110 publica                    : #{nuevo}")
json.dump({"serie": nuevo, "id_publicado": nuevo, "serie_pasada_anterior": serie_art,
           "maximo_local_leido": max_local, "campo_rotation_json": campo,
           "ids_por_debajo_del_campo": max(serie_art, max_local) - campo,
           "regla": "obligacion 124: max(serie del ARTEFACTO anterior, maximo LOCAL leido) + 1, "
                    "nunca el campo de rotation.json",
           "agujas": ["TRIAS", "OJP", "CIF"]},
          open("compose/pasada110_ruido_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada110_ruido_resultado.json")
