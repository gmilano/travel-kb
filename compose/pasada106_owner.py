#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`106-P2` -- nominacion 5 de la 105: CONCENTRACION DE OWNER COMO FILTRO DE RUIDO. CERO RED.

Denominador: los 86 del eje de artefacto (`pasada105_canal_resultado.json`, clave `105-P4c`).

🔴 OBLIGACION 110: se miden LAS DOS DIRECCIONES. Un filtro se juzga por lo que TIRA DE BUENO,
   no solo por lo que caza de malo. Aqui «inventario real» = fila que pasa `pertenece()`.
🔴 `105-D1`: NO se ordena ni se filtra por una cifra extraida de la prosa de la fila. Las
   estrellas se leen del campo `stars` del artefacto, que es un entero, no un regex.
🔴 CONTROL POSITIVO Y NEGATIVO ANTES DE NINGUN VEREDICTO (`104-D2`).
"""
import json, os, sys, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece

C = json.load(open("compose/pasada105_canal_resultado.json", encoding="utf-8"))["105-P4c"]["detalle"]
filas = list(C.values())
N = len(filas)
print(f"=== DENOMINADOR: {N} filas del eje de artefacto de la 105")

# ---- quien es «inventario real»: `pertenece()`, el unico juez que esta KB tiene ----
for f in filas:
    ok, motivo = pertenece(f["slug"], f.get("desc") or "")
    f["DOMINIO"] = ok; f["motivo"] = motivo
reales = [f for f in filas if f["DOMINIO"]]
ruido  = [f for f in filas if not f["DOMINIO"]]
print(f"    inventario REAL (pasa pertenece): {len(reales)}  ·  RUIDO: {len(ruido)}")

# ---- CONTROLES del instrumento, leidos ANTES de los veredictos --------------------
def owners_repetidos(rs):
    c = collections.Counter(r["slug"].split("/")[0].lower() for r in rs)
    return {o for o, n in c.items() if n >= 2}
ctrl_pos = owners_repetidos([{"slug": "a/1"}, {"slug": "a/2"}, {"slug": "b/1"}])  # debe dar {a}
ctrl_neg = owners_repetidos([{"slug": "a/1"}, {"slug": "b/1"}, {"slug": "c/1"}])  # debe dar set()
print(f"  CONTROL POSITIVO (owner repetido, DEBE dar 1): {len(ctrl_pos)} "
      f"{'✅' if ctrl_pos == {'a'} else '🔴'}")
print(f"  CONTROL NEGATIVO (ningun repetido, DEBE dar 0): {len(ctrl_neg)} "
      f"{'✅' if ctrl_neg == set() else '🔴'}")
if ctrl_pos != {"a"} or ctrl_neg != set():
    sys.exit("🔴 ABORTA: los controles de `106-P2` no pasan")

# ---- `106-P2a`: el corte por OWNER ------------------------------------------------
rep = owners_repetidos(filas)
cuenta = collections.Counter(f["slug"].split("/")[0].lower() for f in filas)
descartados_owner = [f for f in filas if f["slug"].split("/")[0].lower() in rep]
print(f"\n=== `106-P2a` corte «>= 2 repos del mismo owner en el barrido»")
print(f"    owners con >= 2 repos: {len(rep)}  ·  DESCARTA {len(descartados_owner)} de {N}")
print(f"    bar sellado: >= 34 (la concentracion publicada 34 de 86 = 0,395)")
for o, n in cuenta.most_common(8):
    print(f"      {o:<28} {n} repos")
P2a = {"bar": ">= 34 de 86", "medido": len(descartados_owner), "N": N,
       "owners_con_2_o_mas": len(rep),
       "estado": "ACIERTO" if len(descartados_owner) >= 34 else "REFUTADA",
       "top_owners": cuenta.most_common(8)}

# ---- `106-P2b`: LAS DOS DIRECCIONES, owner vs piso de estrellas --------------------
print(f"\n=== `106-P2b` las DOS direcciones (obligacion 110)")
def evalua(nombre, descartados):
    d = set(x["slug"] for x in descartados)
    real_tirado = [x for x in reales if x["slug"] in d]
    ruido_cazado = [x for x in ruido if x["slug"] in d]
    return {"filtro": nombre, "descarta_total": len(d),
            "INVENTARIO_REAL_TIRADO": len(real_tirado),
            "ruido_cazado": len(ruido_cazado),
            "ruido_que_deja_pasar": len(ruido) - len(ruido_cazado),
            "reales_tirados": sorted(x["slug"] for x in real_tirado)[:10]}
res = [evalua("owner >= 2", descartados_owner)]
for piso in (1, 2, 5, 10):
    res.append(evalua(f"estrellas < {piso}", [f for f in filas if (f.get("stars") or 0) < piso]))
print(f"    {'filtro':<18} {'descarta':>8} {'REAL TIRADO':>12} {'ruido cazado':>13} {'ruido pasa':>11}")
for r in res:
    print(f"    {r['filtro']:<18} {r['descarta_total']:>8} {r['INVENTARIO_REAL_TIRADO']:>12} "
          f"{r['ruido_cazado']:>13} {r['ruido_que_deja_pasar']:>11}")
owner_tira = res[0]["INVENTARIO_REAL_TIRADO"]
mejor_piso = min(res[1:], key=lambda r: r["INVENTARIO_REAL_TIRADO"])
P2b = {"owner_tira_real": owner_tira,
       "mejor_piso_estrellas": mejor_piso["filtro"],
       "piso_tira_real": mejor_piso["INVENTARIO_REAL_TIRADO"],
       "falsador": "el piso de estrellas tira igual o MENOS que el corte por owner",
       "estado": "ACIERTO" if owner_tira < mejor_piso["INVENTARIO_REAL_TIRADO"] else "REFUTADA",
       "tabla": res}
print(f"\n    corte por owner tira {owner_tira} reales · mejor piso ({mejor_piso['filtro']}) "
      f"tira {mejor_piso['INVENTARIO_REAL_TIRADO']} => `106-P2b` {P2b['estado']}")

json.dump({"106-P2a": P2a, "106-P2b": P2b, "N": N, "reales": len(reales), "ruido": len(ruido),
           "reales_slugs": sorted(x["slug"] for x in reales)},
          open("compose/pasada106_owner.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada106_owner.json")
