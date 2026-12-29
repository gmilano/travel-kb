#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🔴 AUDITORIA DE MI PROPIO ACIERTO: `109-P1a` dio 0,0000 y el sello declaro que su clase
negativa tiene DENOMINADOR 3. Obligacion 136 obliga a mirar la TASA BASE del filtro nuevo
sobre material que NO es de viaje. CERO RED.

La pregunta: `v2` admite 69 de 98 donde `pertenece()` admitia 7. ¿Es RECUPERACION o es
PERMISIVIDAD? Los terminos `route`, `stop`, `transport`, `bus`, `metro` son genericos.
🔴 La aguja `SIRI` de la 108 es el control natural: `total_count` 25.597 y `DOMINIO_si` = 0
   -- la 108 la declaro HOMONIMO. Si `v2` admite esas 30, `v2` esta mal.
"""
import json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
from pasada109_admision_v2 import compuesto, pertenece_v2, NUEVOS_17, LIMPIOS_11

d = json.load(open("compose/pasada108_ruido_resultado.json", encoding="utf-8"))
print("=== ADMISION POR AGUJA -- `pertenece()` vs `v2 OR capa` (11 terminos limpios)\n")
print(f"    {'aguja':<18} {'n':>3} {'pert()':>7} {'v2+capa':>8}   lectura")
tot = {}
detalle = {}
for s in d["sondas"]:
    fs = s.get("si", []) + s.get("no", [])
    if not fs: continue
    p = [r for r in fs if pertenece(r["slug"], r["desc"])[0]]
    v = [r for r in fs if compuesto(r["slug"], r["desc"], LIMPIOS_11, True)[0]]
    tot[s["aguja"]] = (len(fs), len(p), len(v))
    detalle[s["aguja"]] = {"admitidos_v2": [r["slug"] for r in v],
                           "admitidos_pert": [r["slug"] for r in p],
                           "nuevos_en_v2": [{"slug": r["slug"], "desc": r["desc"],
                                             "estrellas": r["estrellas"]}
                                            for r in v if r not in p]}
    nota = ""
    if s["aguja"] == "SIRI":
        nota = "🔴 la 108 la declaro HOMONIMO (25.597 resultados, 0 de dominio)"
    print(f"    {s['aguja']:<18} {len(fs):>3} {len(p):>7} {len(v):>8}   {nota}")

print("\n=== 🔴 EL CONTROL QUE DECIDE: las 30 filas de la aguja `SIRI`")
siri = next(s for s in d["sondas"] if s["aguja"] == "SIRI")
fs = siri.get("si", []) + siri.get("no", [])
adm = [r for r in fs if compuesto(r["slug"], r["desc"], LIMPIOS_11, True)[0]]
print(f"    `pertenece()` admitia: {sum(1 for r in fs if pertenece(r['slug'], r['desc'])[0])} de {len(fs)}")
print(f"    `v2 OR capa`  admite : {len(adm)} de {len(fs)}")
print("\n    Las admitidas por `v2`, con el termino que las admitio:")
for r in adm:
    ok_v2, m = pertenece_v2(r["slug"], r["desc"], LIMPIOS_11, True)
    via = f"v2 via {m['dominio']}" if ok_v2 else "capa"
    print(f"      ⚠️ {r['slug']} [{r['estrellas']}★]  <- {via}")
    print(f"         :: {(r['desc'] or '')[:130]}")

json.dump({"por_aguja": tot, "detalle": detalle,
           "siri_admitidas_por_v2": [r["slug"] for r in adm],
           "siri_denominador": len(fs)},
          open("compose/pasada109_tasa_base_v2.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada109_tasa_base_v2.json")
