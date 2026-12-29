#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido de la pasada 114. Obligacion 124 + `112-D6`: se mide ANTES de escribir
contenido, desde max(serie del ARTEFACTO 113, maximo LOCAL leido) + 1, nunca desde el campo
de `rotation.json` (`travel: 23`). `114-D1`: el operador que lee el maximo local admite SOLO
MARCADO entre el lema y el numero -- la version laxa resucita la numeracion #238 que `94-D3`
declaro ABANDONADA."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M = json.load(open("compose/pasada114_medida_local.json", encoding="utf-8"))
out = {
 "serie": M["serie_ruido_que_publica_la_114"],
 "id_publicado": M["serie_ruido_que_publica_la_114"],
 "serie_pasada_anterior": M["serie_ruido_artefacto_113"],
 "maximo_local_leido_ANTES_de_escribir": M["serie_ruido_max_local_ANTES_de_escribir"],
 "campo_rotation_json": 23,
 "ids_por_encima_del_campo": M["ids_por_encima_del_campo"],
 "regla": "obligacion 124 + 112-D6: max(53,53)+1 = 54, medido ANTES de escribir contenido",
 "114-D1": M["114-D1"],
 "agujas": ["ONE Record","DATEX","IFOPT","HAFAS","ATPCO","AIDX","TOMP","HTNG","MDS","VDV"],
 "publicacion_canonica": "agents/trending.md (unica; en los demas ficheros va sin negrita, como referencia cruzada)",
}
assert out["serie"] == 54
json.dump(out, open("compose/pasada114_ruido_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
