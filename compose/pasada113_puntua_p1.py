#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puntuacion de `113-P1a/b/c` sobre las 8 agujas LIMPIAS, mas el analisis post-hoc de
`total_count` DECLARADO COMO POST-HOC. CERO RED."""
import json, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
E = json.load(open("compose/pasada113_etiquetas.json", encoding="utf-8"))["por_aguja"]
LIM = {t: r for t, r in E.items() if r["grupo"] == "LIMPIA"}
TODAS = E

def supera(r): return r["precision"] > 0.50

print("=== `113-P1a` -- cuantas agujas superan el 50 %")
n_lim = sum(supera(r) for r in LIM.values())
print(f"  cota sellada: >= 6 de 12. 🔴 `113-D2`: el sello traia TAMBIEN la regla que saca del")
print(f"  denominador las agujas contaminadas, y la obligacion 133 pedia FRACCION, no recuento.")
print(f"  Conversion DECLARADA: 6/12 = 0,50 => sobre las {len(LIM)} limpias la cota es >= 4.")
print(f"  MEDIDO: {n_lim} de {len(LIM)} ({[t for t,r in LIM.items() if supera(r)]})")
print(f"  tasa base sellada: 3 de 11 = 27,3 % => esperado {0.273*len(LIM):.1f} de {len(LIM)}")
v1 = "REFUTADA" if n_lim < 4 else "ACIERTO"
print(f"  ⇒ `113-P1a` **{v1}**  (y sobre las 12, {sum(supera(r) for r in TODAS.values())} de 12,")
print(f"     que tampoco llega a la cota absoluta de 6: la conversion NO cambia el veredicto)")

print("\n=== `113-P1b` -- la hipotesis FORMATO vs PROGRAMA (sellada antes de mirar)")
for cl, cota in (("FORMATO", "> la mitad"), ("PROGRAMA", "< la mitad")):
    sub = {t: r for t, r in LIM.items() if r["clase_a_priori"] == cl}
    k = sum(supera(r) for r in sub.values())
    if cl == "FORMATO":
        ok = k > len(sub)/2
        print(f"  FORMATO limpias: {k} de {len(sub)} superan el 50 % (cota: > {len(sub)/2:.1f}) "
              f"⇒ **{'ACIERTO' if ok else 'REFUTADA'}**")
        vF = "ACIERTO" if ok else "REFUTADA"
    else:
        ok = k < len(sub)/2
        print(f"  PROGRAMA limpias: {k} de {len(sub)} superan el 50 % (cota: < {len(sub)/2:.1f}) "
              f"⇒ **{'ACIERTO' if ok else 'REFUTADA'}**")
        vP = "ACIERTO" if ok else "REFUTADA"
print("  🔑 Las dos mitades caen en DIRECCIONES OPUESTAS: la clase que se predijo captadora no capta")
print("     NADA (0 de 5) y la unica aguja que capta es de la clase que se predijo esteril.")

print("\n=== `113-P1c` -- FORMATO/PROGRAMA contra `largo >= 5` (`Patron 177`)")
def aciertos(crit, univ):
    return sum(1 for r in univ.values() if crit(r) == supera(r))
cF = lambda r: r["clase_a_priori"] == "FORMATO"
cL = lambda r: r["largo"] >= 5
for nom, univ in (("8 LIMPIAS", LIM), ("las 12 (sombra incluida)", TODAS)):
    aF, aL = aciertos(cF, univ), aciertos(cL, univ)
    print(f"  sobre {nom:<26} FORMATO/PROGRAMA {aF} de {len(univ)} · largo>=5 {aL} de {len(univ)}")
aF, aL = aciertos(cF, LIM), aciertos(cL, LIM)
v1c = "ACIERTO" if aF > aL else "REFUTADA"
print(f"  cota: el criterio FORMATO clasifica ESTRICTAMENTE MAS que el largo. "
      f"MEDIDO {aF} contra {aL} ⇒ **{v1c}**")
print("  🔑 Refutada EN LA DIRECCION CONTRARIA: el confundido que este sobre declaro COMO confundido")
print("     resulta ser el MECANISMO, y el criterio sellado queda por DEBAJO del azar (6/6).")

print("\n=== POST-HOC, DECLARADO POST-HOC Y NO PUNTUADO: `total_count` como predictor GRATIS")
print("  🔴 El umbral de abajo se eligio DESPUES de ver los datos. Esto NO es un acierto de esta")
print("     pasada: es una hipotesis PARA LA 114, y se sella como tal. (`109`: FN 0,0000 en muestra.)")
for t, r in sorted(TODAS.items(), key=lambda kv: kv[1]["total_count"]):
    print(f"    {t:<14} total_count={r['total_count']:>7}  precision={r['precision']:.4f}  "
          f"{'SUPERA' if supera(r) else ''}")
cT = lambda r: r["total_count"] <= 100
aT = aciertos(cT, TODAS)
fallos = [t for t, r in TODAS.items() if cT(r) != supera(r)]
print(f"  criterio `total_count <= 100` sobre las 12: {aT} de 12 (unico fallo: {fallos})")
print(f"  contra largo>=5 {aciertos(cL,TODAS)} de 12 y FORMATO {aciertos(cF,TODAS)} de 12.")
json.dump({"113-P1a": {"cota_sellada": ">= 6 de 12 (recuento absoluto)",
   "cota_convertida": f">= 4 de {len(LIM)} limpias (6/12 = 0,50)", "medido_limpias": n_lim,
   "medido_las_12": sum(supera(r) for r in TODAS.values()), "veredicto": v1,
   "la_conversion_cambia_el_veredicto": False},
 "113-P1b": {"FORMATO": vF, "PROGRAMA": vP,
   "nota": "las dos mitades caen en direcciones opuestas"},
 "113-P1c": {"aciertos_FORMATO_limpias": aF, "aciertos_largo_limpias": aL, "veredicto": v1c,
   "aciertos_FORMATO_12": aciertos(cF,TODAS), "aciertos_largo_12": aciertos(cL,TODAS)},
 "post_hoc_total_count": {"criterio": "total_count <= 100", "aciertos_sobre_12": aT,
   "fallos": fallos, "PUNTUADO": False,
   "motivo": "umbral elegido DESPUES de ver los datos; se nomina para la 114 con prueba fuera de muestra"}},
 open("compose/pasada113_p1_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
