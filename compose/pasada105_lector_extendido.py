#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesiones EXTENDIDO -- pasada 105 (travel). LA LICENCIA SE LEE DEL FICHERO.

Hereda `pasada103_lector_concesion.py` (18 grafias x 2 ramas) y le ANADE, POR DELANTE,
las 10 familias que `105-P3a` demostro que faltaban o que salian MAL:
  🔴 EL ORDEN ES EL ARREGLO. `CC-BY` casa `Creative Commons Attribution`, que es PREFIJO de
     `Creative Commons Attribution-NonCommercial`, y se probaba ANTES => una NO COMERCIAL
     salia etiquetada `CC-BY` y la restriccion desaparecia sin dejar rastro.
  📌 Se anaden tambien las PROPIETARIAS en castellano y portugues (nominacion 2 de retail,
     pendiente desde su pasada 90 y nunca aplicada aqui).

🔴 GUARDIA DE CONCESION VACIA (`Patron 148`): un fichero de familia permisiva por debajo de
   900 B se marca SOSPECHOSO, no VACIO. `105-M2` deja escrito que la guardia tiene al menos
   un falso positivo CONOCIDO: `valhalla/valhalla` publica un `LICENSE.md` de 45 B que es un
   PUNTERO a `COPYING`, y `COPYING` es MIT literal. Tamanyo pequenyo != sin concesion.
"""
import subprocess, json, re, sys, hashlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pasada103_lector_concesion import GRAFIAS, RAMAS, FAMILIAS, raw

NO_COMERCIALES = [
 ("PolyForm Noncommercial", r'PolyForm Noncommercial License'),
 ("PolyForm Strict",        r'PolyForm Strict License'),
 ("CC-BY-NC",               r'Creative Commons Attribution-?\s*NonCommercial|\bCC[ -]BY[ -]NC\b'),
 ("CC-BY-ND",               r'Creative Commons Attribution-?\s*NoDerivat'),
 ("BUSL-1.1",               r'Business Source License'),
 ("Elastic-2.0",            r'Elastic License 2\.0'),
 ("SSPL-1.0",               r'Server Side Public License'),
 ("Commons Clause",         r'Commons Clause'),
 ("PROPIETARIA (es)",       r'\bPROPIETARI[OA]\b|TODOS LOS DERECHOS RESERVADOS|Licencia P[uú]blica General'),
 ("PROPIETARIA (pt)",       r'TODOS OS DIREITOS RESERVADOS|Licen[çc]a P[uú]blica Geral'),
 # 🔴 `105-D8`, cazado sobre `MobilityData/gbfs` (933*), LA NORMA GBFS: un fichero CC 3.0
 #    abre `Creative Commons Legal Code` y pone el NOMBRE de la licencia en OTRA LINEA, de
 #    modo que `Creative Commons Attribution` NO CASA y el fichero sale `SIN FAMILIA
 #    RECONOCIDA`. Es el defecto GEMELO del de `105-P3a`: alli las palabras sobraban
 #    (prefijo), aqui estan SEPARADAS. La variante NC va primero, por la misma razon.
 ("CC-BY-NC (3.0)", r'Creative Commons Legal Code[\s\S]{0,120}?Attribution-?\s*NonCommercial'),
]
# despues de TODAS las no comerciales y antes de las permisivas heredadas:
CC30 = [("CC-BY (3.0)", r'Creative Commons Legal Code[\s\S]{0,120}?Attribution')]
FAMILIAS_EXT = NO_COMERCIALES + CC30 + FAMILIAS   # 🔴 las NC PRIMERO: el orden ES el arreglo
PERMISIVAS = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense",
              "MIT (zh)","Apache-2.0 (zh)"}
GUARDIA_B = 900

def familia_ext(txt):
    for nom, rx in FAMILIAS_EXT:
        if re.search(rx, txt, re.I | re.S): return nom
    return None

def lee(slug):
    sondas = 0
    for rama in RAMAS:
        for g in GRAFIAS:
            sondas += 1
            t, url = raw(slug, rama, g)
            if t is None: continue
            b = t.encode("utf-8"); fam = familia_ext(t) or "SIN FAMILIA RECONOCIDA"
            r = {"slug": slug, "concesion": fam, "bytes": len(b),
                 "huella": hashlib.sha256(b).hexdigest()[:12],
                 "ruta": f"{rama}/{g}", "sondas": sondas,
                 "primeras": t.strip().replace("\n", " ")[:110]}
            # --- guardia de concesion vacia (`Patron 148`) ---
            r["bajo_guardia"] = (fam in PERMISIVAS and len(b) < GUARDIA_B)
            if r["bajo_guardia"]:
                otro = re.search(r'\b(COPYING|LICENSE[-.\w]*|LICENCE[-.\w]*)\b', t)
                r["ES_PUNTERO"] = bool(re.search(
                    r'\b(see|véase|vease|ver|refer to|contained in|found in)\b.{0,40}'
                    r'(COPYING|LICEN[SC]E)', t, re.I | re.S)) or (len(b) < 120 and bool(otro))
                r["apunta_a"] = otro.group(1) if otro else None
            return r
    return {"slug": slug, "concesion": "SIN CONCESION LEGIBLE", "sondas": sondas,
            "bytes": None, "bajo_guardia": False,
            "nota": "no existe o es privado (obligacion 82)"}

if __name__ == "__main__":
    print(json.dumps([lee(s) for s in sys.argv[1:]], ensure_ascii=False, indent=1))
