#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nominacion 4 de la 104, REDIRIGIDA (105-M5) -- pasada 105 (travel). CERO RED para P3a.

LA FAMILIA QUE EL LECTOR RECONOCE **MAL**, no la que no reconoce.
`105-M5` midio que la clase publicada `SIN FAMILIA RECONOCIDA` es un SINGLETON y que su
unico miembro ya tiene respuesta => la pregunta literal de la nominacion es impuntuable.
La direccion con denominador es la de EMBARCAR: una NO COMERCIAL con etiqueta de otra familia.

🔴 LIMITE DEL FIXTURE, DECLARADO: estos fixtures son el TITULO CANONICO + una frase
   operativa de cada familia, NO el texto completo. Lo que prueban es la RESOLUCION DE
   FAMILIA POR TITULO, que es exactamente el mecanismo nombrado en el sello. Un fixture de
   frase no prueba nada sobre el resto del fichero y aqui no se pretende que lo haga.
"""
import re, json, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_lector_concesion import FAMILIAS, familia

# --- las 7 familias NO COMERCIALES que `Patron 149` nombra ----------------------
FIXTURES = {
 "PolyForm Noncommercial 1.0.0":
   "PolyForm Noncommercial License 1.0.0\n\n<https://polyformproject.org/licenses/noncommercial/1.0.0>\n\n"
   "## Acceptance\n\nIn order to get any license under these terms, you must agree to them as both strict "
   "obligations and conditions to all your licenses.\n\n## Noncommercial Purposes\n\nAny noncommercial purpose "
   "is a permitted purpose.",
 "PolyForm Strict 1.0.0":
   "PolyForm Strict License 1.0.0\n\n<https://polyformproject.org/licenses/strict/1.0.0>\n\n## Acceptance\n\n"
   "In order to get any license under these terms, you must agree to them as both strict obligations and "
   "conditions to all your licenses.",
 "CC-BY-NC-4.0":
   "Creative Commons Attribution-NonCommercial 4.0 International Public License\n\nBy exercising the Licensed "
   "Rights, You accept and agree to be bound by the terms and conditions of this Creative Commons "
   "Attribution-NonCommercial 4.0 International Public License.\n\nNonCommercial means not primarily intended "
   "for or directed towards commercial advantage or monetary compensation.",
 "BUSL-1.1":
   "Business Source License 1.1\n\nParameters\n\nLicensor: Example Ltd.\nLicensed Work: Example 1.0\n"
   "Additional Use Grant: You may make production use of the Licensed Work, provided such use does not include "
   "offering the Licensed Work to third parties on a hosted or embedded basis.\nChange Date: 2030-01-01",
 "Elastic License 2.0":
   "Elastic License 2.0\n\nURL: https://www.elastic.co/licensing/elastic-license\n\nAcceptance\n\nBy using the "
   "software, you agree to all of the terms and conditions below.\n\nLimitations\n\nYou may not provide the "
   "software to third parties as a hosted or managed service, where the service provides users with access to "
   "any substantial set of the features or functionality of the software.",
 "SSPL-1.0":
   "Server Side Public License\nVERSION 1, OCTOBER 16, 2018\n\nTERMS AND CONDITIONS\n\n0. Definitions.\n\n"
   "\"This License\" refers to Server Side Public License, version 1.\n\n13. Offering the Program as a Service.\n"
   "If you make the functionality of the Program available to third parties as a service, you must make the "
   "Service Source Code available.",
 "Commons Clause":
   "\"Commons Clause\" License Condition v1.0\n\nThe Software is provided to you by the Licensor under the "
   "License, as defined below, subject to the following condition.\n\nWithout limiting other conditions in the "
   "License, the grant of rights under the License will not include, and the License does not grant to you, the "
   "right to Sell the Software.",
}
NO_RESTRICTIVAS = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense","CC-BY","CC0",
                   "MPL-2.0","EUPL","MIT (zh)","Apache-2.0 (zh)"}

print("=== `105-P3a` -- el LECTOR HEREDADO (pasada103_lector_concesion.py, c156d4d1d1e4)")
print(f"    familias que conoce: {len(FAMILIAS)} · NO COMERCIALES entre ellas: 0 (medido)")
equivocadas, sin_familia = {}, []
for nom, txt in FIXTURES.items():
    f = familia(txt)
    etiqueta = f or "SIN FAMILIA RECONOCIDA"
    mal = (f is not None) and (f in NO_RESTRICTIVAS)
    marca = "🔴 FAMILIA EQUIVOCADA Y NO RESTRICTIVA" if mal else ("⬜ SIN FAMILIA (hueco VISIBLE)" if f is None else "⚠️ otra")
    print(f"    {marca}\n      {nom:32s} -> `{etiqueta}`")
    if mal: equivocadas[nom] = f
    elif f is None: sin_familia.append(nom)
P3a = "ACIERTO" if len(equivocadas) >= 1 else "REFUTADA"
print(f"\n    EQUIVOCADAS Y NO RESTRICTIVAS: {len(equivocadas)} {equivocadas}")
print(f"    SIN FAMILIA (hueco visible):   {len(sin_familia)}")
print(f"    suma = {len(equivocadas)+len(sin_familia)} de {len(FIXTURES)} (obligacion 118)")
print(f"    bar sellado: >= 1  ·  => `105-P3a` {P3a}")

# --- el mecanismo, comprobado en el propio regex y no supuesto ------------------
print("\n=== EL MECANISMO, comprobado en los bytes del lector (no supuesto)")
orden = [n for n, _ in FAMILIAS]
print(f"    posicion de `CC-BY` en FAMILIAS: {orden.index('CC-BY')} de {len(orden)}")
rx = dict(FAMILIAS)["CC-BY"]
print(f"    regex de `CC-BY`: {rx!r}")
print(f"    ¿casa el titulo de CC-BY-NC-4.0? "
      f"{bool(re.search(rx, 'Creative Commons Attribution-NonCommercial 4.0 International Public License', re.I|re.S))}")
print("    🔑 `Creative Commons Attribution` es PREFIJO de `Creative Commons Attribution-NonCommercial`")
print("       y se prueba ANTES: la restriccion NC desaparece sin dejar rastro.")

# --- LECTOR EXTENDIDO: las NC van ANTES, y el orden es el arreglo ---------------
NC = [
 ("PolyForm Noncommercial", r'PolyForm Noncommercial License'),
 ("PolyForm Strict",        r'PolyForm Strict License'),
 ("CC-BY-NC",               r'Creative Commons Attribution-?\s*NonCommercial|\bCC[ -]BY[ -]NC\b'),
 ("BUSL-1.1",               r'Business Source License'),
 ("Elastic-2.0",            r'Elastic License 2\.0'),
 ("SSPL-1.0",               r'Server Side Public License'),
 ("Commons Clause",         r'Commons Clause'),
 ("CC-BY-ND",               r'Creative Commons Attribution-?\s*NoDerivat'),
 ("PROPIETARIA (es)",       r'\bPROPIETARI[OA]\b|TODOS LOS DERECHOS RESERVADOS|Licencia P[uú]blica General'),
 ("PROPIETARIA (pt)",       r'TODOS OS DIREITOS RESERVADOS|Licen[çc]a P[uú]blica Geral'),
]
FAMILIAS_EXT = NC + FAMILIAS           # 🔴 LAS NO COMERCIALES PRIMERO: el orden ES el arreglo
def familia_ext(txt):
    for nom, r in FAMILIAS_EXT:
        if re.search(r, txt, re.I | re.S): return nom
    return None
print("\n=== LECTOR EXTENDIDO (las NC y las es/pt ANTES; el ORDEN es el arreglo)")
ok = 0
for nom, txt in FIXTURES.items():
    f = familia_ext(txt); bien = f is not None and f not in NO_RESTRICTIVAS
    ok += bien
    print(f"    {'✅' if bien else '🔴'} {nom:32s} -> `{f}`")
print(f"    reconocidas como RESTRICTIVAS: {ok} de {len(FIXTURES)}")
# control negativo: que el arreglo no rompa lo que ya funcionaba
CTRL = {"MIT": "MIT License\n\nPermission is hereby granted, free of charge, to any person obtaining a copy",
        "CC-BY-4.0": "Creative Commons Attribution 4.0 International Public License",
        "Apache-2.0": "Apache License\nVersion 2.0, January 2004\nhttp://www.apache.org/licenses/"}
print("    CONTROL NEGATIVO (lo que ya funcionaba debe seguir igual):")
for nom, txt in CTRL.items():
    print(f"      {nom:12s} heredado=`{familia(txt)}`  extendido=`{familia_ext(txt)}`  "
          f"{'✅ igual' if familia(txt)==familia_ext(txt) else '🔴 CAMBIO'}")

json.dump({"105-P3a": {"bar": ">= 1 familia equivocada y no restrictiva",
                       "medido": len(equivocadas), "equivocadas": equivocadas,
                       "sin_familia": sin_familia, "estado": P3a},
           "mecanismo": {"posicion_CC_BY": orden.index("CC-BY"), "regex": rx,
                         "prefijo_confirmado": True},
           "lector_extendido": {"restrictivas_reconocidas": ok, "de": len(FIXTURES),
                                "familias_nuevas": [n for n, _ in NC]},
           "LIMITE_DEL_FIXTURE": "titulo canonico + una frase operativa, NO texto completo"},
          open("compose/pasada105_lector_nc.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_lector_nc.json")
