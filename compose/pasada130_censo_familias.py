#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`130-M1` -- EL CENSO QUE LA NOMINACION 1 DE LA 129 EXIGE ANTES DEL SELLO.

La nominacion dice literalmente: «Sellese el bar DESPUES de contar cuantas
familias tiene el listado, no antes» y «cuentese por FAMILIA, no por fichero del
corpus» (`128-M1`: el corpus no contiene lo que no contiene).

Esto CUENTA. No predice nada. CERO RED.

Salida: cuantas familias declara `TITULO` en `lector_concesion_v4.py`, y para
cuantas de ellas existe un texto CANONICO en `spdx/license-list-data` que pueda
servir de sujeto al test del verbo.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lector_concesion_v4 import TITULO, VERBO_OTORGA   # noqa: E402

# Mapa familia-del-lector -> id SPDX del texto canonico.
# Las dos entradas PARAGUAS (`GPL`, `LGPL`) no nombran version: se les asigna la
# version mas ANTIGUA de su familia y se declara que son paraguas, no una licencia.
SPDX = {
 "EPL-2.0": "EPL-2.0", "EUPL-1.2": "EUPL-1.2", "OSL-3.0": "OSL-3.0",
 "AFL-3.0": "AFL-3.0", "MPL-2.0": "MPL-2.0",
 "LGPL-3.0": "LGPL-3.0-only", "LGPL-2.1": "LGPL-2.1-only",
 "LGPL": "LGPL-2.0-only", "AGPL-3.0": "AGPL-3.0-only",
 "GPL-3.0": "GPL-3.0-only", "GPL-2.0": "GPL-2.0-only", "GPL": "GPL-1.0-only",
 "Apache-2.0": "Apache-2.0", "MIT": "MIT",
 "BSD-3": "BSD-3-Clause", "BSD-2": "BSD-2-Clause", "ISC": "ISC",
 "CC-BY-SA-4.0": "CC-BY-SA-4.0", "CC-BY-4.0": "CC-BY-4.0", "CC0": "CC0-1.0",
 "ODbL": "ODbL-1.0", "Unlicense": "Unlicense",
 "BUSL": "BUSL-1.1", "Elastic": "Elastic-2.0",
}
PARAGUAS = {"GPL", "LGPL"}

if __name__ == "__main__":
    fams = [n for n, _ in TITULO]
    dup = len(fams) - len(set(fams))
    out = {
     "familias_en_TITULO": len(fams),
     "familias_distintas": len(set(fams)),
     "duplicadas": dup,
     "con_texto_canonico_SPDX": sum(1 for f in fams if f in SPDX),
     "SIN_mapa_SPDX": [f for f in fams if f not in SPDX],
     "paraguas_sin_version_propia": sorted(PARAGUAS),
     "verbos_declarados_en_VERBO_OTORGA": len(VERBO_OTORGA),
     "familias": [{"familia": f, "spdx": SPDX.get(f), "paraguas": f in PARAGUAS}
                  for f in fams],
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))
