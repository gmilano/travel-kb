#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificacion REGIONAL corregida -- pasada 116 (travel). CERO RED.

116-D9: el verificador localizaba la cabecera con `re.match(r'^### EMEA\\s*$')` y la
COMPROBABA con `split("### EMEA")`, una SUBCADENA. La subcadena coincidio con una
mencion EN PROSA Y ENTRE COMILLAS INVERSAS (`intel/market.md:4331`, "`### EMEA`"),
escrita por una pasada anterior al describir esta misma convencion. Aborto en vez de
pasar mal -- direccion segura-- pero habria impedido una publicacion correcta.
🔑 Misma raiz que 116-D1: LOCALIZAR y COMPROBAR con operadores de distinta severidad.
Regla: el mismo operador anclado a linea en los DOS lados.
"""
import json, re
RUTA = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
rel = open(RUTA, encoding="utf-8").read()
ls = rel.splitlines()

def linea_de(r):
    for i, l in enumerate(ls, 1):
        if re.match(r'^### ' + re.escape(r) + r'\s*$', l):
            return i
    return None

# control del propio operador: la mencion en prosa NO debe contar como cabecera
menciones_en_prosa = len(re.findall(r'`### EMEA`', rel))
cabeceras_EMEA = len([1 for l in ls if re.match(r'^### EMEA\s*$', l)])

res = {"por_region": {}, "control_operador_116_D9": {
    "menciones_de_'### EMEA'_EN_PROSA": menciones_en_prosa,
    "cabeceras_reales_ancladas_a_linea": cabeceras_EMEA,
    "la_subcadena_habria_contado": menciones_en_prosa + cabeceras_EMEA,
    "por_eso_se_ancla_a_linea": True}}
ok = True
for r in REGIONES:
    i = linea_de(r)
    sig = ls[i] if i and i < len(ls) else ""
    abre = sig.startswith("#### Añadido pasada 116")
    ok &= bool(abre)
    res["por_region"][r] = {"linea_cabecera": i, "linea_siguiente": sig[:60], "abre_con_116": abre}

res["cabeceras_opportunities_by_region"] = len(re.findall(r'^## Opportunities by region', rel, re.M))
res["secciones_Global"] = len(re.findall(r'^### Global\b', rel, re.M))
res["bloques_116"] = len(re.findall(r'^#### Añadido pasada 116', rel, re.M))
res["lineas"] = len(ls)
res["TODO_OK"] = bool(ok and res["cabeceras_opportunities_by_region"] == 1
                      and res["secciones_Global"] == 0 and res["bloques_116"] == 4)
assert res["TODO_OK"], f"ABORTA: {res}"
json.dump(res, open("compose/pasada116_insercion_regional.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
