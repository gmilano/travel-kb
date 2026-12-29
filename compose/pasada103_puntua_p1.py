#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puntuacion de `103-P1` -- diccionario de anti-dominio contra la clasificacion de la 102.

🔴 HALLAZGO QUE CAMBIA EL VEREDICTO: **EL CONJUNTO DE PRUEBA DE 122 ITEMS NO EXISTE.**
   La nominacion 1 de la 102 dice literal: *"esta pasada deja 122 items clasificados a
   mano en `compose/pasada102_barrido_clasificado.json`, que es el conjunto de prueba"*.
   **Es falso.** El fichero guarda:
       industria            -> 56 ITEMS, con slug, desc, stars, pushed
       descartes.colision   -> **31, UNA CIFRA**  (los slugs NO se guardaron)
       descartes.sin_palabra_viaje -> **35, UNA CIFRA**
   ⇒ `103-P1a` (acuerdo sobre los 122) y `103-P1b` (cazar los 31 de colision) son
     **IMPUNTUABLES: su denominador no existe como items.** Solo `103-P1c` se puede medir.
   🔑 **Obligacion 111 aplicada a una nominacion, que es de donde vino `102-D8`.**
"""
import json, os, importlib.util
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m
ad = carga("compose/pasada103_antidominio.py", "ad")

cl = json.load(open("compose/pasada102_barrido_clasificado.json", encoding='utf-8'))
ind = cl["industria"]

falsos_neg, aciertos = [], []
for slug, it in ind.items():
    ok, mot = ad.pertenece(slug, it.get("desc") or "")
    (aciertos if ok else falsos_neg).append(
        {"slug": slug, "desc": (it.get("desc") or "")[:90], "stars": it.get("stars"),
         "motivo": mot})

n = len(ind)
res = {
 "103-P1a": {"estado": "IMPUNTUABLE",
   "razon": "el conjunto de 122 items no existe: descartes.colision=31 y "
            "descartes.sin_palabra_viaje=35 se guardaron como CIFRAS, sin slugs"},
 "103-P1b": {"estado": "IMPUNTUABLE",
   "razon": "los 31 slugs de colision nunca se guardaron"},
 "103-P1c": {
   "estado": "PUNTUABLE",
   "unidad": "items",
   "denominador_56": n,
   "bar_sellado": "< 0,10 (<= 5 de 56)",
   "falsos_negativos": len(falsos_neg),
   "proporcion": round(len(falsos_neg) / n, 4),
   "veredicto": "ACIERTO" if (len(falsos_neg) / n) < 0.10 else "REFUTADA",
   "detalle_falsos_negativos": falsos_neg},
 "aciertos_n": len(aciertos),
 "suma_comprobada": len(aciertos) + len(falsos_neg),
}
# reparto de por que fallo cada falso negativo (obligacion 118)
rep = {}
for x in falsos_neg:
    k = ("ANTI:" + ",".join(x["motivo"]["clase_anti"])) if x["motivo"]["anti"] else (
        "sin_DOMINIO" if not x["motivo"]["dominio"] else "sin_VIAJE_PROPIO")
    rep[k] = rep.get(k, 0) + 1
res["103-P1c"]["reparto_de_fallos"] = rep
res["103-P1c"]["reparto_suma"] = sum(rep.values())
print(json.dumps(res, ensure_ascii=False, indent=1))
json.dump(res, open("compose/pasada103_p1_resultado.json", "w", encoding='utf-8'),
          ensure_ascii=False, indent=1)
