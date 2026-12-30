#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""122-M2 (travel). CERO RED. Analisis ESTRUCTURAL de `compose/lector_concesion_mod.py`.

Metodo de la pasada 89 de retail que funciono: la taxonomia se deriva del FLUJO DE
CONTROL del clasificador, no de los cuerpos. Aqui se derivan DOS clases, las dos
visibles leyendo SOLO el modulo:

  (a) SIN ENTRADA: familias que el lector NO PUEDE devolver nunca, aunque el cuerpo
      sea inequivoco. Se contrastan contra las familias que esta KB PUBLICA.
  (b) SOMBREADAS: familias cuyo texto canonico NOMBRA a un pariente que esta ANTES
      en la lista de prioridad. `familia()` devuelve el PRIMER match, asi que el
      pariente se lleva el veredicto. Patron 226 (EPL->GPL-2.0) es UN caso de esta
      clase, no la clase entera.

No se abre ni un cuerpo: la prediccion de (b) se SELLA y se verifica con red despues.
"""
import re, json, os, collections

RAIZ = "/tmp/travel-kb"
MOD = os.path.join(RAIZ, "compose/lector_concesion_mod.py")
src = open(MOD, encoding='utf-8').read()

# --- orden de prioridad LEIDO DEL MODULO, no transcrito a mano ---
bloque = src.split("FAMILIAS = [")[1].split("\n]")[0]
orden = re.findall(r'\(\s*"([^"]+)"\s*,', bloque)
prioridad = {}
for i, f in enumerate(orden):
    prioridad.setdefault(f, i)          # primera aparicion = la que gana
NOMBRES = re.findall(r'"([^"]+)"', src.split("NOMBRES = [")[1].split("]")[0])
RAMAS = re.findall(r'"([^"]+)"', src.split("RAMAS = [")[1].split("]")[0])

# --- parentesco DECLARADO: quien nombra a quien en su propio texto canonico ---
# (relacion de DERIVACION, no de contenido: se sella y se verifica con red)
PARENTESCO = {
 "LGPL":  ["GPL-3.0", "GPL-2.0"],       # la LGPL se define POR REFERENCIA a la GPL
 "EPL":   ["GPL-2.0"],                  # Secondary License = GPL-2.0  (Patron 226, medido)
 "EUPL":  ["MPL-2.0", "GPL-2.0", "GPL-3.0", "AGPL-3.0", "EPL", "OSL"],  # apendice
 "AGPL-3.0": ["GPL-3.0"],
 "OSL":   [], "AFL": [], "PolyForm": [],
}

sin_entrada, sombreadas = [], []
for hijo, padres in PARENTESCO.items():
    if hijo not in prioridad:
        sin_entrada.append(hijo)
    antes = [p for p in padres if p in prioridad
             and (hijo not in prioridad or prioridad[p] < prioridad[hijo])]
    if antes:
        sombreadas.append({"familia": hijo,
                           "tiene_entrada_propia": hijo in prioridad,
                           "indice_propio": prioridad.get(hijo),
                           "parientes_ANTES_en_la_lista": [
                               {"familia": p, "indice": prioridad[p]} for p in antes]})

# --- (a) consecuencia: que familias PUBLICA esta KB que el lector no puede devolver ---
OCHO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
# etiqueta semantica (obligacion 143): SPDX-ish con limite de palabra, no marca tipografica
ETI = r'\b(OSL-3\.0|AFL-3\.0|EPL-2\.0|EPL-1\.0|LGPL-3\.0|LGPL-2\.1|EUPL-1\.2|PolyForm[A-Za-z-]*|SSPL-1\.0|CDDL-1\.[01]|Artistic-2\.0|Zlib|CeCILL[A-Z-]*)\b'
pub = collections.Counter(); donde = collections.defaultdict(list)
for f in OCHO:
    for n, l in enumerate(open(os.path.join(RAIZ, f), encoding='utf-8'), 1):
        for m in set(re.findall(ETI, l)):
            pub[m] += 1
            if len(donde[m]) < 3: donde[m].append("%s:%d" % (f, n))

def raiz_fam(e):
    return {"OSL-3.0":"OSL","AFL-3.0":"AFL","EPL-2.0":"EPL","EPL-1.0":"EPL",
            "LGPL-3.0":"LGPL","LGPL-2.1":"LGPL","EUPL-1.2":"EUPL"}.get(e, e.split("-")[0])

publicadas_no_devolvibles = {}
for e, c in pub.items():
    r = raiz_fam(e)
    if r not in prioridad:
        publicadas_no_devolvibles[e] = {"ocurrencias": c, "familia_raiz": r,
                                        "en_FAMILIAS": False, "ejemplos": donde[e]}

out = {
 "CERO_RED": True, "pasada": 122, "instrumento": "122-M2 (analisis estructural)",
 "modulo_leido": "compose/lector_concesion_mod.py",
 "orden_de_prioridad_LEIDO": orden,
 "n_entradas": len(orden), "n_familias_distintas": len(prioridad),
 "rutas_del_lector": {"nombres": len(NOMBRES), "ramas": len(RAMAS),
                      "producto": len(NOMBRES)*len(RAMAS)},
 "A_SIN_ENTRADA_no_devolvible_jamas": sorted(sin_entrada),
 "B_SOMBREADAS_pariente_antes_en_la_lista": sombreadas,
 "C_familias_PUBLICADAS_por_la_KB_que_el_lector_NO_PUEDE_DEVOLVER":
     dict(sorted(publicadas_no_devolvibles.items(), key=lambda kv: -kv[1]["ocurrencias"])),
 "total_ocurrencias_publicadas_no_devolvibles":
     sum(v["ocurrencias"] for v in publicadas_no_devolvibles.values()),
 "CONTROL_positivo_MIT_Apache_SI_tienen_entrada":
     {k: (k in prioridad) for k in ["MIT", "Apache-2.0", "GPL-3.0", "AGPL-3.0"]},
}
print(json.dumps(out, ensure_ascii=False, indent=1))
