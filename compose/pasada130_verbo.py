#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`130-P1` -- EL TEST DEL VERBO SOBRE LAS 24 FAMILIAS, CONTRA EL TEXTO CANONICO.

Nominacion 1 de la 129, con la restriccion que ella misma impuso:
  - por FAMILIA, no por fichero del corpus (`128-M1`: el corpus no contiene lo
    que no contiene).
  - el sujeto es el texto CANONICO de `spdx/license-list-data`, no una copia
    publicada por un repositorio cualquiera.
  - el lector NO se toca antes de medir.

Red minima: solo `raw.githubusercontent.com/spdx/license-list-data`.
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lector_concesion_v4 import concede, familia, autotest   # noqa: E402
from pasada130_censo_familias import SPDX, PARAGUAS          # noqa: E402

BASE = "https://raw.githubusercontent.com/spdx/license-list-data/main/text/%s.txt"
CACHE = os.path.join(HERE, "pasada130_spdx")

# Ya MEDIDO por la 129 (`129-D6`): se declara de antemano y NO cuenta como
# hallazgo nuevo de esta cota.
YA_DECLARADA = {"EPL-2.0"}


def trae(spdx_id):
    """Devuelve (texto, codigo). Cachea en disco: el texto canonico no cambia."""
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, spdx_id + ".txt")
    if os.path.exists(f):
        with open(f, encoding="utf-8") as fh:
            return fh.read(), "cache"
    r = subprocess.run(
        ["curl", "-s", "-m", "30", "-w", "\n%{http_code}", BASE % spdx_id],
        capture_output=True, text=True)
    p = r.stdout.rsplit("\n", 1)
    if len(p) != 2:
        return None, "SIN_RESPUESTA"
    cuerpo, code = p[0], p[1].strip()
    if code != "200":
        return None, code
    with open(f, "w", encoding="utf-8") as fh:
        fh.write(cuerpo)
    return cuerpo, "200"


if __name__ == "__main__":
    if not autotest():
        sys.exit("🔴 los dos controles del lector no pasan -- no se publica nada")
    print()
    filas, no_servidos = [], []
    for fam, sid in SPDX.items():
        txt, code = trae(sid)
        if txt is None:
            no_servidos.append({"familia": fam, "spdx": sid, "http": code})
            continue
        ok, v, q, g = concede(txt)
        fnom, via = familia(txt)
        filas.append({
            "familia": fam, "spdx": sid, "http": code,
            "bytes": len(txt.encode()),
            "CONCEDE": ok, "verbos": v, "n_verbos": len(v),
            "punteros": q, "niegan": g,
            "familia_RECONOCIDA": fnom, "via": via,
            "RECONOCE_SU_PROPIA_FAMILIA": fnom == fam,
            "paraguas": fam in PARAGUAS,
        })
    fallan = [f["familia"] for f in filas if not f["CONCEDE"]]
    nuevas = [f for f in fallan if f not in YA_DECLARADA]
    out = {
     "servidos": len(filas), "no_servidos": no_servidos,
     "NO_CONCEDEN": sorted(fallan), "n_NO_CONCEDEN": len(fallan),
     "NUEVAS_sin_contar_las_ya_declaradas": sorted(nuevas), "n_NUEVAS": len(nuevas),
     "ya_declaradas_por_la_129": sorted(YA_DECLARADA),
     "NO_RECONOCEN_SU_PROPIA_FAMILIA": sorted(
         f["familia"] for f in filas if not f["RECONOCE_SU_PROPIA_FAMILIA"]),
     "BAR_130_P1": ">= 4 de 24 NO CONCEDEN, con EPL-2.0 dentro => >= 3 NUEVAS",
     "VEREDICTO": ("ACIERTO" if len(fallan) >= 4 and len(nuevas) >= 3
                   else "REFUTADA"),
     "filas": filas,
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))
