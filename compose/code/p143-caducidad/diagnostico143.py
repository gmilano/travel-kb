#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`143-D1`/`143-D2` -- por que el control de REPRODUCCION da 17 y no 19, y por que el
control POSITIVO sellado (`odoo/odoo`) falla. CERO RED. Se corre ANTES de publicar la cota."""
import json, sys
sys.path.insert(0, "compose/code/p143-caducidad")
import fam143 as F

LOS19 = json.load(open("compose/code/p141-contradiccion/contradice141.json"))
pob = sorted(set(LOS19["slugs_contradiccion"]) | set(LOS19["slugs_asimetria"]))

c141 = F.celdas_con(F.V_141)
base_141, multi = F.contradicen(c141, solo=set(pob))

print(f"=== CONTROL DE REPRODUCCION: la 141 midio 19 sobre SUS ficheros; hoy da {len(base_141)} ===")
perdidos = sorted(set(pob) - set(base_141))
print(f"slugs de la poblacion que HOY ya no se contradicen: {len(perdidos)}")
for s in perdidos:
    cs = c141[s]
    print(f"\n--- {s}  ({len(cs)} celdas hoy) ---")
    for c in cs:
        print(f"    {c['ref']:34s} -> {sorted(c['fam'])}")
