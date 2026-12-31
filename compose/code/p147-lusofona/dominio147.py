#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""147-P1: clasificacion de dominio de los 30 primeros de `roteiro de viagem`
enumerados por `updated`. Las DOS lecturas se publican (leccion de 146-P1:
una criba aplicada despues de ver el resultado no se cobra; aqui las dos
lecturas se fijan ANTES y se publican juntas).

Lectura ESTRICTA  : el repositorio ES de dominio travel.
Lectura INCLUSIVA : ademas cuenta el que trae una capacidad de travel nombrada
                    dentro de un repositorio que no es de travel.
"""
import json, pathlib
p = pathlib.Path(__file__).with_name("lusofona147.json")
d = json.load(open(p, encoding="utf-8"))
items = d["items"][:30]

# Clasificacion a mano, leyendo nombre + descripcion. Se nombra el motivo.
FUERA_ESTRICTA = {
    "davigaborim/claude-skills-ptbr":
        "coleccion de skills de Claude Code; una de las tres es 'roteiro de viagem' "
        "=> capacidad de travel DENTRO de un repo de herramientas, no repo de travel",
    "PedroZef/agente-financeiro-com-MCP":
        "chat de inteligencia financiera; ninguna capacidad de travel => COLISION real de la aguja",
}
INCLUSIVA_RECUPERA = {"davigaborim/claude-skills-ptbr"}

res = {"total_count_REDERIVADO": d["total_count"], "n_clasificados": len(items),
       "heredado_de_146": 248, "filas": []}
est = inc = 0
for it in items:
    fn = it["full_name"]
    e = fn not in FUERA_ESTRICTA
    i = e or (fn in INCLUSIVA_RECUPERA)
    est += e; inc += i
    res["filas"].append({
        "slug": fn, "estrellas": it["stargazers_count"],
        "rama": it["default_branch"],
        "licencia_API": (it.get("license") or {}).get("spdx_id"),
        "dominio_estricto": e, "dominio_inclusivo": i,
        "motivo_exclusion": FUERA_ESTRICTA.get(fn),
    })
res["ESTRICTA_en_dominio"] = est
res["INCLUSIVA_en_dominio"] = inc
res["techo_estrellas"] = max(x["stargazers_count"] for x in items)
res["n_con_0_estrellas"] = sum(1 for x in items if x["stargazers_count"] == 0)
res["n_licencia_declarada_API"] = sum(
    1 for x in items if (x.get("license") or {}).get("spdx_id") not in (None, "NOASSERTION"))
res["ramas"] = {}
for x in items:
    res["ramas"][x["default_branch"]] = res["ramas"].get(x["default_branch"], 0) + 1
print(json.dumps(res, ensure_ascii=False, indent=1))
