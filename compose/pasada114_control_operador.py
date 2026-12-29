#!/usr/bin/env python3 -I
"""pasada 114 (travel) -- CONTROL NEGATIVO Y POSITIVO DEL OPERADOR de 114-P1 (obligacion 140),
ejecutado e impreso ANTES de descargar una sola ficha nueva. CERO RED.
Obligacion 141: se imprimen los RECUENTOS INTERMEDIOS, no solo los totales.
Obligacion 135: las etiquetas las escribio la 113, no este instrumento."""
import json, os, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = json.load(open(os.path.join(RAIZ, "compose/pasada113_etiquetas.json")))["por_aguja"]

UMBRAL = 100          # ajustado EN MUESTRA por la 113
LARGO_MIN = 5         # criterio rival, que GANO en la 113

def capta_real(a):  return E[a]["precision"] > 0.50
def pred_total(a):  return E[a]["total_count"] <= UMBRAL
def pred_largo(a):  return E[a]["largo"] >= LARGO_MIN
def pred_mayor(a):  return False          # clase mayoritaria: "ninguna capta"

agujas = list(E)
filas = []
for a in agujas:
    real = capta_real(a)
    filas.append({
      "aguja": a, "total_count": E[a]["total_count"], "largo": E[a]["largo"],
      "positivos_de_30": E[a]["positivos"], "precision": E[a]["precision"],
      "CAPTA_REAL": real,
      "pred_total_count<=100": pred_total(a), "acierta_total": pred_total(a) == real,
      "pred_largo>=5": pred_largo(a),        "acierta_largo": pred_largo(a) == real,
      "pred_mayoritaria": False,             "acierta_mayoritaria": False == real,
    })

ac_total = sum(f["acierta_total"] for f in filas)
ac_largo = sum(f["acierta_largo"] for f in filas)
ac_mayor = sum(f["acierta_mayoritaria"] for f in filas)
captan   = sum(f["CAPTA_REAL"] for f in filas)
fallos_total = [f["aguja"] for f in filas if not f["acierta_total"]]

# --- CONTROL NEGATIVO (140): el operador DEBE poder devolver el valor que falsa ---
control_negativo = len(fallos_total) >= 1
# --- CONTROL POSITIVO (89-D2 de retail): DEBE reproducir el 11 de 12 que midio la 113 ---
control_positivo = (ac_total == 11)

# --- obligacion 141: donde DISCREPAN los clasificadores, no solo sus totales ---
discrepan_total_vs_largo = [f["aguja"] for f in filas
                            if f["pred_total_count<=100"] != f["pred_largo>=5"]]
discrepan_total_vs_mayor = [f["aguja"] for f in filas
                            if f["pred_total_count<=100"] != f["pred_mayoritaria"]]

out = {
 "n_agujas_en_muestra_de_ajuste": len(agujas),
 "fichas_por_aguja": 30,
 "captan_de_verdad": f"{captan} de {len(agujas)}",
 "tasa_base_en_esta_muestra": round(captan/len(agujas), 4),
 "aciertos": {"total_count<=100": ac_total, "largo>=5": ac_largo, "clase_mayoritaria": ac_mayor},
 "CONTROL_NEGATIVO_140": {
   "exigencia": "el umbral DEBE clasificar MAL al menos una aguja de su propia muestra de ajuste",
   "agujas_mal_clasificadas": fallos_total,
   "resultado": "PASA" if control_negativo else "FALLA => 114-P1a/b/c NO MEDIBLES",
 },
 "CONTROL_POSITIVO_89-D2": {
   "exigencia": "el umbral DEBE reproducir el 11 de 12 en muestra que midio la 113",
   "medido": ac_total,
   "resultado": "PASA" if control_positivo else "FALLA => el operador no es el de la 113",
 },
 "OBLIGACION_141_recuentos_intermedios": {
   "discrepan_total_count_vs_largo": discrepan_total_vs_largo,
   "n_discrepancias_total_vs_largo": len(discrepan_total_vs_largo),
   "discrepan_total_count_vs_mayoritaria": discrepan_total_vs_mayor,
   "n_discrepancias_total_vs_mayoritaria": len(discrepan_total_vs_mayor),
   "nota": "dos clasificadores con el MISMO total pueden discrepar aguja a aguja; "
           "sin esta lista, un empate de totales se lee como acuerdo (113-D1)",
 },
 "por_aguja": filas,
}
json.dump(out, open(os.path.join(RAIZ, "compose/pasada114_control_operador.json"), "w"),
          indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in out.items() if k != "por_aguja"}, indent=1, ensure_ascii=False))
print()
print(f"{'aguja':<14}{'total_count':>12}{'largo':>7}{'pos/30':>8}{'prec':>8}  {'REAL':<6}{'tc<=100':<9}{'largo>=5':<10}{'mayor':<6}")
for f in filas:
    print(f"{f['aguja']:<14}{f['total_count']:>12}{f['largo']:>7}{f['positivos_de_30']:>8}"
          f"{f['precision']:>8}  {str(f['CAPTA_REAL']):<6}"
          f"{('OK' if f['acierta_total'] else 'MAL'):<9}"
          f"{('OK' if f['acierta_largo'] else 'MAL'):<10}"
          f"{('OK' if f['acierta_mayoritaria'] else 'MAL'):<6}")
if not (control_negativo and control_positivo):
    sys.exit(3)
