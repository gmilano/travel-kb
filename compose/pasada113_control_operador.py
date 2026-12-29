#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OBLIGACION 140, estrenada por la 113: CONTROL NEGATIVO DEL OPERADOR de `113-P1`, ejecutado e
impreso ANTES de descargar una sola ficha nueva. CERO RED: solo lee las etiquetas YA ESCRITAS por
la 112 (obligacion 135: no las escribio el instrumento que aqui se juzga).

El operador es: contar agujas con precision de dominio > 0.50 sobre 30 fichas.
 - CONTROL NEGATIVO: las 8 agujas-PALABRA de la 112 (240 fichas). DEBE devolver 0 de 8.
 - CONTROL POSITIVO (`retail 89-D2`): las 3 agujas-OBJETO (90 fichas). DEBE devolver 3 de 3.
 - MITAD BARATA DE LA 140 (`112-D4`): ningun nombre de aguja de la 113 puede estar en CAPAS.
"""
import ast, json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

AGUJAS_113 = {"NeTEx":("FORMATO",5), "TransXChange":("FORMATO",12), "EDIFACT":("FORMATO",7),
              "GBFS":("FORMATO",4), "OSDM":("FORMATO",4), "SSIM":("FORMATO",4),
              "VDS":("FORMATO",3), "SSM":("FORMATO",3), "NDC":("PROGRAMA",3),
              "PADIS":("PROGRAMA",5), "OpenTravel":("PROGRAMA",10), "CIN":("PROGRAMA",3)}

# ---- el OPERADOR, tal cual se usara con el dato nuevo: una sola definicion, sin ramas ----
def operador(precisiones, umbral=0.50):
    """Devuelve cuantas agujas superan ESTRICTAMENTE el umbral."""
    return sum(1 for p in precisiones.values() if p > umbral)

# ---- fichas y etiquetas de la 112, leidas (no escritas aqui) ----
cru = json.load(open("compose/pasada112_agujas8_crudo.json", encoding="utf-8"))
src = open("compose/pasada112_etiquetas.py", encoding="utf-8").read()
arb = ast.parse(src)
tablas = {}
for n in arb.body:
    if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name):
        try: tablas[n.targets[0].id] = ast.literal_eval(n.value)
        except Exception: pass

P3 = cru["agujas_112-P3"]; P2C = cru["agujas_112-P2c"]
pos3 = tablas.get("P3_POS", {})
prec_neg = {}
for t in P3:
    n = len(cru["por_termino"][t]["fichas"])
    prec_neg[t] = (len(pos3.get(t, [])) / n) if n else 0.0
POS_OBJ = {"bcbp": tablas["BCBP_POS"], "emrtd": tablas["EMRTD_POS"],
           "pkpass": tablas.get("PKPASS_POS", [])}
prec_pos = {}
for t in P2C:
    n = len(cru["por_termino"][t]["fichas"])
    prec_pos[t] = (len(POS_OBJ.get(t, [])) / n) if n else 0.0

print("=== CONTROL NEGATIVO del operador: las 8 agujas-PALABRA ya etiquetadas por la 112")
for t, p in prec_neg.items():
    print(f"    {t:<24} {len(pos3.get(t,[])):>2}/{len(cru['por_termino'][t]['fichas']):<3} = {p:.4f}")
neg = operador(prec_neg)
print(f"  >>> el operador devuelve {neg} de {len(prec_neg)}  (DEBE ser 0)")

print("\n=== CONTROL POSITIVO del operador: las 3 agujas-OBJETO")
for t, p in prec_pos.items():
    print(f"    {t:<24} {len(POS_OBJ.get(t,[])):>2}/{len(cru['por_termino'][t]['fichas']):<3} = {p:.4f}")
pos = operador(prec_pos)
print(f"  >>> el operador devuelve {pos} de {len(prec_pos)}  (DEBE ser 3)")

print("\n=== MITAD BARATA de la 140 (`112-D4`): ningun nombre de aguja dentro de los 120 POST-PODA")
# 🔴 `113-D1`: la PRIMERA corrida de esta comprobacion leyo un scrape RECURSIVO de
# `pasada112_poda.json` (140 cadenas, claves y prosa incluidas) en vez de los 120 terminos
# sellados. Dio los MISMOS 4 choques por casualidad, y coincidir no valida el metodo.
# Version correcta: CAPAS de `pasada106_capas.py` (128) MENOS los 8 podados por la 112 = 120.
CAPAS = None
for n in ast.parse(open("compose/pasada106_capas.py", encoding="utf-8").read()).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CAPAS":
        CAPAS = ast.literal_eval(n.value)
assert CAPAS is not None, "ABORTA: no se halla CAPAS en pasada106_capas.py"
todos = [t for v in CAPAS.values() for t in v]
PODA = set(json.load(open("compose/pasada112_poda.json", encoding="utf-8"))["poda"])
post = {t.lower() for t in todos} - {p.lower() for p in PODA}
assert len(todos) == 128 and len(PODA) == 8 and len(post) == 120, \
    f"ABORTA: vocabulario {len(todos)}/{len(PODA)}/{len(post)}, se esperaba 128/8/120"
print(f"    CAPAS {len(todos)} terminos - {len(PODA)} podados = {len(post)} POST-PODA (sellado: 120)")
choques = sorted(a for a in AGUJAS_113 if a.lower() in post)
limpias = [a for a in AGUJAS_113 if a not in choques]
print(f"    🔴 agujas CONTAMINADAS (fuera del denominador, por el sello): {choques}")
print(f"    ✅ agujas LIMPIAS, denominador de `113-P1`: {len(limpias)} -> {limpias}")
for cl in ("FORMATO", "PROGRAMA"):
    print(f"       {cl}: {[a for a in limpias if AGUJAS_113[a][0] == cl]}")
print(f"       largo >= 5: {[a for a in limpias if AGUJAS_113[a][1] >= 5]}")
print(f"       largo <= 4: {[a for a in limpias if AGUJAS_113[a][1] <= 4]}")
print("    🔴 `113-D2`: el sello escribio la cota de `113-P1a` como RECUENTO ABSOLUTO (>= 6 de 12)")
print("       y en el mismo sobre una regla que ENCOGE el denominador. La obligacion 133 pedia")
print("       FRACCION. Se convierte y se declara: 6/12 = 0,50 => la cota sobre 8 limpias es >= 4.")

ok_neg, ok_pos = (neg == 0), (pos == 3)
print("\n" + "="*78)
print(f"  CONTROL NEGATIVO {'PASA' if ok_neg else '🔴 FALLA'}: el operador SI puede devolver un valor "
      f"por debajo de la cota de `113-P1a` (6).")
print(f"  CONTROL POSITIVO {'PASA' if ok_pos else '🔴 FALLA'}: y SI puede devolver uno por encima.")
veredicto = "MEDIBLE" if (ok_neg and ok_pos) else "NO MEDIBLE"
print(f"  ⇒ `113-P1a` queda declarada **{veredicto}** (obligacion 140).")
json.dump({"operador": "contar agujas con precision de dominio > 0.50 sobre 30 fichas",
  "control_negativo": {"clase": "8 agujas-PALABRA de la 112, 240 fichas ya etiquetadas",
     "precisiones": prec_neg, "devuelve": neg, "debe_devolver": 0, "pasa": ok_neg},
  "control_positivo": {"clase": "3 agujas-OBJETO de la 112, 90 fichas ya etiquetadas",
     "precisiones": prec_pos, "devuelve": pos, "debe_devolver": 3, "pasa": ok_pos},
  "mitad_barata_112-D4": {"vocabulario_post_poda": len(post), "contaminadas": choques,
     "limpias": limpias, "denominador_de_113-P1": len(limpias),
     "por_clase": {c: [a for a in limpias if AGUJAS_113[a][0] == c] for c in ("FORMATO","PROGRAMA")},
     "por_largo": {"ge5": [a for a in limpias if AGUJAS_113[a][1] >= 5],
                   "le4": [a for a in limpias if AGUJAS_113[a][1] <= 4]}},
 "113-D1": "la primera corrida leyo un scrape recursivo de 140 cadenas en vez de los 120 sellados; dio los mismos 4 choques por casualidad y coincidir no valida el metodo",
 "113-D2": "el sello escribio la cota de 113-P1a como recuento absoluto (>=6 de 12) junto a una regla que encoge el denominador; la obligacion 133 pedia fraccion. Convertida y declarada: 6/12=0,50 => >=4 de 8",
  "veredicto_113-P1a": veredicto,
  "ejecutado": "ANTES de descargar una sola ficha nueva; cero red"},
 open("compose/pasada113_control_operador.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
sys.exit(0 if (ok_neg and ok_pos) else 1)
