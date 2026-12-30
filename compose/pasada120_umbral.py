#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""120-P3: el umbral de homonimos, puntuado contra las 8 filas que la 119 leyo A MANO.
CERO RED. Fuente: compose/pasada119_hermanos.json (ARTEFACTO).

Nominacion 3 de la 119: «fijar un umbral (p. ej. <= 3 homonimos) y medir su precision
contra las 8 filas de esta pasada leidas a mano. NO re-nominar "busca hermanos" sin este
umbral: el operador sin el fabrica parentescos.»

Sellado en 120-P3: >= 4 de las 8 quedaran RECHAZADAS (> 3 homonimos).
Sellado en 120-P3a: >= 1 tendra EXACTAMENTE 1 homonimo.
Declarado en el sobre: la fila 1 (0chu0, 5 homonimos) ya estaba a la vista.
"""
import json, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
her = json.load(open(os.path.join(RAIZ, "compose/pasada119_hermanos.json"), encoding='utf-8'))
UMBRAL = 3

filas = []
for d in her["detalle_de_los_8"]:
    h = d["hermanos_mismo_nombre_otro_dueno"]
    conceden = d["HERMANOS_QUE_CONCEDEN"]
    # los hermanos CONCRETOS que la 119 conto como concesion, para poder mirarlos
    quienes = [x.get("slug") for x in d.get("detalle", []) if x.get("familia_LEIDA")]
    estrellas = {x.get("slug"): x.get("estrellas") for x in d.get("detalle", [])}
    filas.append({
        "slug_del_censo": d["slug_del_censo"],
        "homonimos": h,
        "hermanos_que_conceden": conceden,
        "ADMITIDO_POR_EL_UMBRAL": h <= UMBRAL,
        "hermanos_concedentes_nombrados": quienes,
        "estrellas_de_los_hermanos": estrellas,
    })

rechazadas = [f for f in filas if not f["ADMITIDO_POR_EL_UMBRAL"]]
admitidas  = [f for f in filas if f["ADMITIDO_POR_EL_UMBRAL"]]
exactamente_1 = [f for f in filas if f["homonimos"] == 1]

# Control en los dos sentidos (obligacion 140) ANTES de leer el veredicto:
# el umbral debe ADMITIR un reparto de 1 y RECHAZAR uno de 99.
ctrl_pos = (1 <= UMBRAL)
ctrl_neg = not (99 <= UMBRAL)

out = {
 "CERO_RED": True,
 "fuente": "compose/pasada119_hermanos.json (ARTEFACTO de la 119)",
 "UMBRAL": UMBRAL,
 "control_positivo_admite_1_espera_True": ctrl_pos,
 "control_negativo_rechaza_99_espera_False": ctrl_neg,
 "denominador": len(filas),
 "reparto_de_homonimos": sorted([f["homonimos"] for f in filas]),
 "COTA_120_P3": {
   "enunciado": ">= 4 de las 8 RECHAZADAS por el umbral <= 3 homonimos",
   "rechazadas": len(rechazadas),
   "quienes": [f["slug_del_censo"] for f in rechazadas],
   "VEREDICTO": "ACIERTO" if len(rechazadas) >= 4 else "REFUTADA",
 },
 "COTA_120_P3a": {
   "enunciado": ">= 1 fila con EXACTAMENTE 1 homonimo",
   "cuantas": len(exactamente_1),
   "quienes": [f["slug_del_censo"] for f in exactamente_1],
   "VEREDICTO": "ACIERTO" if len(exactamente_1) >= 1 else "REFUTADA",
 },
 "admitidas_por_el_umbral": [f["slug_del_censo"] for f in admitidas],
 "filas": filas,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
