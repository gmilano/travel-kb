#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puntuacion de `115-P1a/b`. CERO RED salvo una verificacion de cuenta declarada POST-HOC.
Obligacion 141: cuando dos clasificadores empatan en el total se imprime EN QUE AGUJAS
DISCREPAN -- es literalmente lo que `114-P1b` necesito para no leerse como acuerdo."""
import json, os, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

et = json.load(open("compose/pasada115_etiquetas.json", encoding="utf-8"))["por_aguja"]
ctrl = json.load(open("compose/pasada115_control_operador.json", encoding="utf-8"))
AG = list(et.keys())
real = {a: et[a]["CAPTA"] for a in AG}

# --- TRES columnas de la regla, y se dice de donde sale cada una -------------------
SELLADA  = ctrl["regla_a_priori"]                      # el sobre, A PRIORI
VERIFICADA = dict(SELLADA)                             # + `org:` sobre las cuentas NOMBRADAS
for a, v in ctrl["verificacion_cuentas"].items():
    if v["cuenta_a_priori"] is not None:
        VERIFICADA[a] = bool(v["existe"])
# POST-HOC: `ACIWorld` aparecio EN LAS PROPIAS FICHAS de ACRIS, no en una consulta previa.
r = subprocess.run(["gh","api","-X","GET","search/repositories","-f","q=user:ACIWorld",
                    "-f","per_page=1"], capture_output=True, text=True)
aci = json.loads(r.stdout).get("total_count") if r.returncode == 0 else None
POSTHOC = dict(VERIFICADA); POSTHOC["ACRIS"] = bool(aci)

CLAS = {
 "regla_SELLADA_a_priori": SELLADA,
 "regla_VERIFICADA_org":   VERIFICADA,
 "regla_POSTHOC_con_ACIWorld": POSTHOC,
 "largo>=5":        {a: len(a) >= 5 for a in AG},
 "total_count<=100":{a: (et[a]["total_count"] or 10**9) <= 100 for a in AG},
 "clase_mayoritaria_ninguna_capta": {a: False for a in AG},
}
aciertos = {k: sum(1 for a in AG if v[a] == real[a]) for k, v in CLAS.items()}

print("="*104)
print(f"REAL: captan {sum(real.values())} de 10 -> {[a for a in AG if real[a]]}")
print(f"TASA BASE re-derivada al sellar: 21,2 % -> esperaba 2,12 captadoras. Medido: {sum(real.values())}.")
print("="*104)
print(f"{'aguja':<9}{'tc':>7}{'largo':>6}{'prec':>8}{'REAL':>7} | "
      + "".join(f"{k.split('_')[0][:9]:>10}" for k in CLAS))
for a in AG:
    print(f"{a:<9}{str(et[a]['total_count']):>7}{len(a):>6}{str(et[a]['precision']):>8}"
          f"{'CAPTA' if real[a] else 'no':>7} | "
          + "".join(f"{('SI' if CLAS[k][a] else 'no') + ('✓' if CLAS[k][a]==real[a] else '✗'):>10}" for k in CLAS))
print("-"*104)
for k, n in aciertos.items(): print(f"  {k:<34} {n:>2} de 10")

# --- obligacion 141: DONDE discrepan los que empatan -------------------------------
mayor = aciertos["clase_mayoritaria_ninguna_capta"]
regla = aciertos["regla_VERIFICADA_org"]
disc = {}
for k in ["largo>=5", "total_count<=100", "clase_mayoritaria_ninguna_capta"]:
    d = [a for a in AG if CLAS[k][a] != CLAS["regla_VERIFICADA_org"][a]]
    disc[f"regla_vs_{k}"] = d
    empate = aciertos[k] == regla
    print(f"\n  regla_VERIFICADA vs {k}: {regla} contra {aciertos[k]}"
          f"{'  🔴 EMPATE' if empate else ''}")
    print(f"    (141) discrepan en {len(d)} de 10 agujas: {d or '(en ninguna)'}")

ver = {
 "115-P1a": {"cota": "la regla acierta ESTRICTAMENTE MAS que la clase mayoritaria",
   "medido": f"{regla} contra {mayor}",
   "veredicto": "ACIERTO" if regla > mayor else "REFUTADA",
   "nota": ("EMPATE a 8: la regla NO bate a «di siempre que no», y los dos coinciden en el TOTAL "
            "discrepando en 2 agujas (GTFS, ITxPT... ver lista). 🔑 Tercer predictor consecutivo "
            "que no bate a la clase mayoritaria en esta KB.") if regla == mayor else ""},
 "115-P1b": {"cota": "la regla acierta ESTRICTAMENTE MAS que `largo>=5` Y que `total_count<=100`",
   "medido": f"regla {regla} · largo {aciertos['largo>=5']} · tc {aciertos['total_count<=100']}",
   "veredicto": ("ACIERTO" if (regla > aciertos["largo>=5"] and regla > aciertos["total_count<=100"])
                 else "REFUTADA"),
   "nota": "bate a `largo>=5` (+2) pero EMPATA con `total_count<=100` a 8, y la cota exigia batir a los DOS"},
}
out = {"n_agujas": 10, "captan": [a for a in AG if real[a]], "aciertos": aciertos,
       "tres_columnas_de_la_regla": {
         "SELLADA_a_priori": aciertos["regla_SELLADA_a_priori"],
         "VERIFICADA_por_consulta_org": aciertos["regla_VERIFICADA_org"],
         "POSTHOC_incluyendo_ACIWorld": aciertos["regla_POSTHOC_con_ACIWorld"],
         "ACIWorld_repos_publicos": aci,
         "lectura": ("la columna que se PUNTUA es la VERIFICADA, porque es la que salio del "
                     "procedimiento PRE-REGISTRADO (`org:` sobre las cuentas NOMBRADAS en el sobre). "
                     "La POSTHOC se publica y NO se puntua: `ACIWorld` aparecio en las fichas de "
                     "ACRIS, es decir en el DATO DE SALIDA, y corregir un clasificador con su propia "
                     "salida es fuga. 🔴 Y la direccion importa: la correccion post-hoc EMPEORA la "
                     "regla (8 -> 7), asi que no se esta eligiendo la columna que conviene.")},
       "OBLIGACION_141_discrepancias": disc, "veredictos": ver}
json.dump(out, open("compose/pasada115_p1_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n" + "="*104)
for k, v in ver.items(): print(f"  {k}: {v['medido']}  ⇒ {v['veredicto']}")
print(f"\n  columnas de la regla: SELLADA={aciertos['regla_SELLADA_a_priori']} · "
      f"VERIFICADA={aciertos['regla_VERIFICADA_org']} · POSTHOC={aciertos['regla_POSTHOC_con_ACIWorld']} "
      f"(`ACIWorld` publica {aci} repos)")
