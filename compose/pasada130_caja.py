#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`130-M3` -- POR QUE FALLAN LAS CUATRO: LA CAJA.

`130-P1` midio QUE familias fallan. Esto mide POR QUE, y es barato: los cuatro
textos estan cacheados en `pasada130_spdx/`. CERO RED.

Hipotesis que se prueba: `familia()` compara con `re.I` y `concede()` NO
(`re.search(p, txt, re.M)`), de modo que las dos mitades del MISMO lector
discrepan en sensibilidad a mayusculas. Si es eso, anadir `re.I` a `concede()`
recupera familias sin tocar ni un patron.

🔴 NO MODIFICA el lector de produccion. Mide un CANDIDATO.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lector_concesion_v4 import VERBO_OTORGA, TITULO, concede   # noqa: E402
from pasada130_censo_familias import SPDX                       # noqa: E402

CACHE = os.path.join(HERE, "pasada130_spdx")


def concede_con_I(txt):
    """El MISMO listado de verbos, con re.I. Unico cambio."""
    v = [n for n, p in VERBO_OTORGA if re.search(p, txt, re.M | re.I)]
    return bool(v), v


def nombra_su_familia(fam, txt):
    """El texto canonico, contiene LITERALMENTE el patron de su propia familia?"""
    pat = dict(TITULO)[fam]
    return bool(re.search(pat, txt, re.I))


if __name__ == "__main__":
    filas = []
    for fam, sid in SPDX.items():
        f = os.path.join(CACHE, sid + ".txt")
        if not os.path.exists(f):
            continue
        txt = open(f, encoding="utf-8").read()
        ok_v4, v4, _, _ = concede(txt)
        ok_I, vI = concede_con_I(txt)
        filas.append({
            "familia": fam, "spdx": sid,
            "v4_CONCEDE": ok_v4, "con_reI_CONCEDE": ok_I,
            "RECUPERADA_SOLO_POR_LA_CAJA": (not ok_v4) and ok_I,
            "verbos_v4": v4, "verbos_con_reI": vI,
            "texto_nombra_su_familia": nombra_su_familia(fam, txt),
        })
    rec = [f["familia"] for f in filas if f["RECUPERADA_SOLO_POR_LA_CAJA"]]
    sigue = [f["familia"] for f in filas
             if not f["v4_CONCEDE"] and not f["con_reI_CONCEDE"]]
    sin_nombre = [f["familia"] for f in filas if not f["texto_nombra_su_familia"]]
    out = {
     "medidas": len(filas),
     "RECUPERADAS_SOLO_ANADIENDO_re_I": sorted(rec), "n": len(rec),
     "SIGUEN_SIN_CONCEDER_con_re_I": sorted(sigue),
     "TEXTO_CANONICO_NO_CONTIENE_SU_PROPIO_NOMBRE": sorted(sin_nombre),
     "interseccion_verbo_y_nombre": sorted(
         set(f["familia"] for f in filas if not f["v4_CONCEDE"]) & set(sin_nombre)),
     "filas": filas,
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))

# ---------------------------------------------------------------------------
# `130-D2` -- DEFECTO DE MI PROPIO INSTRUMENTO, HALLADO ANTES DE PUBLICAR EL
# NUMERO. `nombra_su_familia()` buscaba el patron sobre el texto CRUDO; pero
# `familia()` busca sobre `cab`, que es las 5 primeras lineas no vacias UNIDAS
# con " · ". El patron `GNU GENERAL PUBLIC LICENSE.{0,40}Version 3` exige
# «Version 3» a 40 caracteres, y `.` NO cruza el salto de linea: en el texto
# crudo el titulo canonico lleva un `\n` en medio => NO casa. Con el plegado de
# `familia()` SI casa.
# 🔴 Por eso mi primera medida dijo 6 familias «sin nombre» y la verdad son 3:
# las otras tres son un ARTEFACTO DE NORMALIZACION MIO, no del lector.
# 🔑 Es la ley de `Patrón 244` aplicada a mi propio instrumento: la unidad --aqui
# el PLEGADO DE LINEA-- decide el numero.
def nombra_su_familia_v2(fam, txt):
    """Con EXACTAMENTE la normalizacion de `familia()`: cabecera plegada, y si
    no, los primeros 8000 B (donde `.` tampoco cruza salto, igual que en v4)."""
    import re as _re
    pat = dict(TITULO)[fam]
    cab = " \u00b7 ".join([l.strip() for l in txt.splitlines() if l.strip()][:5])
    return bool(_re.search(pat, cab, _re.I) or _re.search(pat, txt[:8000], _re.I))


def recuento_v2():
    out = []
    for fam, sid in SPDX.items():
        f = os.path.join(CACHE, sid + ".txt")
        if not os.path.exists(f):
            continue
        txt = open(f, encoding="utf-8").read()
        out.append({"familia": fam,
                    "crudo": nombra_su_familia(fam, txt),
                    "plegado_como_familia()": nombra_su_familia_v2(fam, txt)})
    return out
