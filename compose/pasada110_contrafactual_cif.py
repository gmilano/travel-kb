#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`110-M1` (NO SELLADO, se publica como MEDIDA) -- el contrafactual de `cif`. CERO RED.

`Patron 163` ordeno anyadir 17 terminos a DOMINIO, y `cif` era uno de ellos. La 109 lo quito por
CONTAMINACION (era el nombre de una aguja), no por homonimia. La aguja `CIF` de esta pasada
permite preguntar que habria pasado si se hubiera quedado.
"""
import os, json, importlib.util, re
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
_hay_b = lib._NS["_hay_b"]
crudo = json.load(open("compose/pasada110_fabrica_crudo.json", encoding="utf-8"))
etiq = json.load(open("compose/pasada110_etiquetas.json", encoding="utf-8"))

V2_11 = ["bus","coach","timetable","transport","tube","metro","stop","route","departure","arrival","tnds"]
V2_17 = V2_11 + ["transxchange","netex","siri","datex","atoc","cif"]   # los 17 de `Patron 163`

def admite(voc, slug, desc):
    txt = (slug or "").replace("-"," ").replace("_"," ").replace("/"," ") + " " + (desc or "")
    return sorted(set(_hay_b(voc, txt)))

print("=== `110-M1` -- QUE HABRIA PASADO SI `cif` SE HUBIERA QUEDADO EN EL VOCABULARIO")
print(f"    La aguja `CIF` devolvio total_count = {crudo['agujas']['CIF']['total_count']} y "
      f"{crudo['agujas']['CIF']['devueltos']} fichas, **0 de ellas de viaje** (etiquetado a mano).\n")
tabla = []
for aguja, v in crudo["agujas"].items():
    pos = set(etiq["resumen"][aguja]["positivos"])
    for voc, nom in [(V2_11, "v2(11) publicada por la 109"), (V2_17, "los 17 de `Patron 163`")]:
        adm = [f for f in v["fichas"] if admite(voc, f["slug"], f["desc"])]
        fp = [f for f in adm if f["slug"] not in pos]
        fn = [f for f in v["fichas"] if f["slug"] in pos and not admite(voc, f["slug"], f["desc"])]
        tabla.append({"aguja": aguja, "vocabulario": nom, "admitidos": len(adm),
                      "FP": len(fp), "FN": len(fn), "positivos": len(pos),
                      "fp_slugs": [f["slug"] for f in fp][:12]})
print(f"    {'aguja':<7} {'vocabulario':<30} {'admite':<8} {'FP':<6} {'FN de los positivos':<20}")
for t in tabla:
    print(f"    {t['aguja']:<7} {t['vocabulario']:<30} {t['admitidos']:<8} {t['FP']:<6} "
          f"{str(t['FN']) + '/' + str(t['positivos']):<20}")
cif17 = [t for t in tabla if t["aguja"] == "CIF" and "163" in t["vocabulario"]][0]
cif11 = [t for t in tabla if t["aguja"] == "CIF" and "109" in t["vocabulario"]][0]
print(f"\n  🔑 Sobre la aguja `CIF`: el vocabulario de la 109 admite {cif11['admitidos']} de 30; "
      f"los 17 de `Patron 163` admiten {cif17['admitidos']} de 30, **{cif17['FP']} de ellos FALSOS "
      f"POSITIVOS** (CIFAR-10/100, CIFS/SMB, Composite Indicators, neuroimagen, Adobe Commerce).")
print(f"  📌 Y el denominador que lo dimensiona: `CIF` tiene "
      f"**total_count = {crudo['agujas']['CIF']['total_count']}**. El termino que `Patron 163` "
      f"quiso anyadir abre una puerta de ese tamanyo.")
print(f"  🔑 **La 109 quito `cif` por CONTAMINACION DEL LOTE, no por homonimia. Acerto, y por un "
      f"motivo distinto del que escribio.**")
json.dump({"tabla": tabla, "total_count_CIF": crudo["agujas"]["CIF"]["total_count"],
           "V2_11": V2_11, "V2_17": V2_17},
          open("compose/pasada110_contrafactual_cif.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada110_contrafactual_cif.json")
