#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional de la pasada 103 en `intel/market.md`. travel.

🔴 Obligacion 85: las cinco fronteras se MIDEN EN EL FICHERO VIVO dentro de este
   insertador, NO se heredan del puntero. El puntero de la 102 sirve solo para
   COMPROBAR EL DESFASE y poder declararlo (`92-D5`).
🔴 Vocabulario de region CERRADO: North America / EMEA / APAC / LATAM / Global.
   Se ASERTA que `### Global` NO existe dentro del bloque de oportunidades.
🔴 Las CUATRO regiones reciben insercion en la misma pasada. Ninguna seccion LATAM-only.
"""
import re, os, sys, json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = "intel/market.md"
L = open(F, encoding='utf-8').read().split("\n")

REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
PUNTERO_102 = [562, 4080, 8457, 12377, 16681]

# --- medir las fronteras EN EL FICHERO VIVO ---
pos = {}
for i, l in enumerate(L):
    for r in REGIONES:
        if l.strip() == "### " + r and r not in pos:
            pos[r] = i + 1                      # 1-indexado
falta = [r for r in REGIONES if r not in pos]
assert not falta, "no se encuentran las regiones: %s" % falta
# quinta frontera: el primer '## ' despues de LATAM (fin del bloque)
fin = None
for i in range(pos["LATAM"], len(L)):
    if L[i].startswith("## "): fin = i + 1; break
assert fin, "no se encuentra el fin del bloque de oportunidades"
vivas = [pos["North America"], pos["EMEA"], pos["APAC"], pos["LATAM"], fin]
desfase = [v - p for v, p in zip(vivas, PUNTERO_102)]

# --- aserciones de vocabulario cerrado ---
bloque = "\n".join(L[pos["North America"] - 1: fin - 1])
assert "### Global" not in bloque, "### Global NO puede existir en el bloque"
otras = set(re.findall(r'^### (.+)$', bloque, re.M)) - set(REGIONES)
# (las `###` de prosa dentro de cada region son admisibles; se publican para auditoria)

TEXTO = json.load(open("compose/pasada103_regional.json", encoding='utf-8'))

# --- insertar al FINAL de cada subseccion de region (antes del siguiente '### ' o del fin) ---
orden = sorted(REGIONES, key=lambda r: pos[r], reverse=True)   # de abajo arriba
for r in orden:
    ini = pos[r]
    sig = fin - 1
    for i in range(ini, fin - 1):
        if L[i].startswith("### ") or L[i].startswith("## "):
            sig = i; break
    L[sig:sig] = TEXTO[r].split("\n")

open(F, "w", encoding='utf-8').write("\n".join(L))
res = {"fronteras_vivas": vivas, "puntero_102": PUNTERO_102, "desfase": desfase,
       "regiones_insertadas": REGIONES, "hay_Global_en_bloque": False,
       "otros_h3_en_el_bloque": sorted(otras)[:8]}
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open("compose/pasada103_insercion_regional.json", "w", encoding='utf-8'),
          ensure_ascii=False, indent=1)
