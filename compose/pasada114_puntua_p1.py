#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puntuacion de `114-P1` FUERA DE MUESTRA. CERO RED.
Obligacion 141: se imprime DONDE discrepan los clasificadores, no solo sus totales."""
import json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E  = json.load(open("compose/pasada114_etiquetas.json", encoding="utf-8"))["por_aguja"]
IN = json.load(open("compose/pasada114_control_operador.json", encoding="utf-8"))

filas = []
for a, v in E.items():
    real = v["CAPTA"]
    p_tc, p_lg, p_my = v["total_count"] <= 100, v["largo"] >= 5, False
    filas.append({"aguja": a, "total_count": v["total_count"], "largo": v["largo"],
                  "precision": v["precision"], "CAPTA_REAL": real,
                  "tc<=100": p_tc, "ok_tc": p_tc == real,
                  "largo>=5": p_lg, "ok_lg": p_lg == real,
                  "mayoritaria": p_my, "ok_my": p_my == real})
n = len(filas)
ac = {"total_count<=100": sum(f["ok_tc"] for f in filas),
      "largo>=5":          sum(f["ok_lg"] for f in filas),
      "clase_mayoritaria": sum(f["ok_my"] for f in filas)}
captan = [f["aguja"] for f in filas if f["CAPTA_REAL"]]

ver = {
 "114-P1a": {"cota": "total_count<=100 acierta >= 8 de 10", "medido": f"{ac['total_count<=100']} de {n}",
   "veredicto": "ACIERTO" if ac["total_count<=100"] >= 8 else "REFUTADA",
   "nota": "SELLADA COMO NO PUNTUABLE (margen +0,2 sobre la clase mayoritaria). Se publica, no se cobra."},
 "114-P1b": {"cota": "total_count<=100 acierta ESTRICTAMENTE MAS que largo>=5",
   "medido": f"{ac['total_count<=100']} contra {ac['largo>=5']}",
   "veredicto": "ACIERTO" if ac["total_count<=100"] > ac["largo>=5"] else "REFUTADA",
   "falsador": "largo>=5 acierta igual o mas -> " + ("FIRA" if ac["largo>=5"] >= ac["total_count<=100"] else "no fira")},
 "114-P1c": {"cota": "total_count<=100 acierta ESTRICTAMENTE MAS que la clase mayoritaria",
   "medido": f"{ac['total_count<=100']} contra {ac['clase_mayoritaria']}",
   "veredicto": "ACIERTO" if ac["total_count<=100"] > ac["clase_mayoritaria"] else "REFUTADA",
   "direccion": "la clase mayoritaria GANA por %d" % (ac["clase_mayoritaria"] - ac["total_count<=100"])
                if ac["clase_mayoritaria"] > ac["total_count<=100"] else "el umbral gana"},
}
comparacion = {
 "EN MUESTRA (las 12 de la 113)":  {**IN["aciertos"], "n": 12,
    "margen_umbral_sobre_mayoritaria": IN["aciertos"]["total_count<=100"] - IN["aciertos"]["clase_mayoritaria"]},
 "FUERA DE MUESTRA (las 10 de la 114)": {**ac, "n": n,
    "margen_umbral_sobre_mayoritaria": ac["total_count<=100"] - ac["clase_mayoritaria"]},
}
# obligacion 141: no basta el total -- donde discrepan
disc = {
 "tc_vs_largo": [f["aguja"] for f in filas if f["tc<=100"] != f["largo>=5"]],
 "tc_vs_mayoritaria": [f["aguja"] for f in filas if f["tc<=100"] != f["mayoritaria"]],
 "nota": "114-P1b sale EMPATE 5-5 en el total; sin esta lista el empate se leeria como acuerdo, "
         "y los dos clasificadores en realidad discrepan en %d de 10 agujas (113-D1).",
}
disc["nota"] = disc["nota"] % len(disc["tc_vs_largo"])
# el mecanismo, medido y no narrado
mec = {"agujas_que_CAPTAN_y_su_total_count": {f["aguja"]: f["total_count"] for f in filas if f["CAPTA_REAL"]},
 "agujas_que_el_umbral_ELIGIO_y_su_precision": {f["aguja"]: f["precision"] for f in filas if f["tc<=100"]},
 "lectura": "las DOS que captan tienen total_count MUY POR ENCIMA del umbral (232 y 1012) y las TRES "
   "que el umbral eligio son homonimia pura (IFOPT=solver no lineal, ATPCO=ATP Cookie/construccion, "
   "HTNG=apellidos vietnamitas). Un total_count bajo dice que el TOKEN ES RARO, no que sea de viaje."}
out = {"n_agujas": n, "captan": captan, "aciertos": ac, "veredictos": ver,
       "comparacion_dentro_fuera_de_muestra": comparacion,
       "OBLIGACION_141_discrepancias": disc, "mecanismo": mec, "por_aguja": filas}
json.dump(out, open("compose/pasada114_p1_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k:v for k,v in out.items() if k!="por_aguja"}, ensure_ascii=False, indent=1))
