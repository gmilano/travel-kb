#!/usr/bin/env python3 -I
"""Serie de ruido de la 115. Obligación 124 + `112-D6`: el id sale del ARTEFACTO anterior y del
máximo LOCAL medido ANTES de escribir, NUNCA del campo de `rotation.json` (`travel: 23`).
`114-D1`: operador ESTRICTO — sólo marcado entre el lema y el `#`, nunca letras."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
m = json.load(open("compose/pasada115_medida_local.json", encoding="utf-8"))
out = {
 "serie": m["serie_ruido_que_publica_la_115"], "id_publicado": 55,
 "serie_pasada_anterior": m["serie_ruido_artefacto_114"],
 "maximo_local_leido_ANTES_de_escribir": m["serie_ruido_max_local_ANTES_de_escribir"],
 "campo_rotation_json": 23, "ids_por_encima_del_campo": m["ids_por_encima_del_campo"],
 "regla": "obligación 124 + 112-D6: max(54, 54) + 1 = 55, medido ANTES de escribir contenido",
 "operadores_141": m["obligacion_141_dos_operadores_de_ruido"],
 "agujas": ["GTFS","AIXM","FIXM","OCPI","ITxPT","SIRI","ACRIS","ARINC","OAG","TAP TSI"],
 "publicacion_canonica": "agents/trending.md (única; en los demás ficheros va como referencia cruzada)",
 "tasa_base_re_derivada": m["tasa_base_aguja_capta"],
}
json.dump(out, open("compose/pasada115_ruido_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ("serie","serie_pasada_anterior",
      "maximo_local_leido_ANTES_de_escribir","campo_rotation_json","ids_por_encima_del_campo")},
      indent=1, ensure_ascii=False))
