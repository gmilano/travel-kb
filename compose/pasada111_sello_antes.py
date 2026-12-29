#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`111-M1b` -- LA PREGUNTA QUE LA NOMINACION 5 NO HIZO. CERO RED.

La nominacion 5 preguntaba si la 103 y la 106 "se sellaron". Se sellaron (en INGLES).
Pero al medir los 60 sobres por el commit que los introdujo aparece algo mayor:
**¿esta el sobre en un commit ANTERIOR al commit del CONTENIDO de su propia pasada?**
Un sobre que viaja EN EL MISMO COMMIT que el contenido que predice no es un sello:
el orden que lo hace auditable es precisamente que el sello PRECEDA.
"""
import json, re, subprocess
CONT = {"agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"}

def git(*a):
    return subprocess.run(["git"]+list(a), capture_output=True, text=True, timeout=300).stdout

d = json.load(open("compose/pasada111_sellos_v2.json", encoding="utf-8"))
filas = d["filas"]
res = []
for f in filas:
    sha = f["sha"]
    toca = {x for x in git("show","--name-only","--format=",sha).splitlines() if x.strip()}
    contenido_en_el_mismo = sorted(toca & CONT)
    res.append({**f, "contenido_en_el_mismo_commit": contenido_en_el_mismo,
                "sello_precede": len(contenido_en_el_mismo) == 0})
precede = [r for r in res if r["sello_precede"]]
junto   = [r for r in res if not r["sello_precede"]]
print(f"=== 60 sobres, medidos por el commit que los introdujo:")
print(f"    {len(precede)} con el sello en un commit SIN contenido (el sello PRECEDE) -> AUDITABLE")
print(f"    {len(junto)} con el sobre EN EL MISMO COMMIT que ficheros de contenido -> NO auditable")
print(f"\n  🔴 los {len(junto)} en que el sobre viaja con el contenido que predice:")
for r in junto:
    print(f"    pasada {r['pasada']:>4}  {r['sha']}  {r['fecha']}  "
          f"{len(r['contenido_en_el_mismo_commit'])} ficheros de contenido en el mismo commit")
print(f"\n  ✅ rango con sello que PRECEDE: pasadas {sorted(r['pasada'] for r in precede)}")
corte = min(r["pasada"] for r in precede) if precede else None
print(f"\n🔑 la disciplina empieza en la pasada {corte}: de ahi en adelante el sello va en commit propio;")
print(f"   antes de ella, {len(junto)} sobres se publicaron JUNTO a su contenido.")
json.dump({"precede": [r["pasada"] for r in precede],
           "junto_al_contenido": [r["pasada"] for r in junto],
           "corte_de_disciplina": corte, "n_precede": len(precede), "n_junto": len(junto),
           "filas": res},
          open("compose/pasada111_sello_antes.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("  escrito compose/pasada111_sello_antes.json")
