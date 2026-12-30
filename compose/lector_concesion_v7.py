#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion v7 -- pasada 135, cota `135-P1`.

TRES CANALES, uno por pregunta, y una BANDERA DE DESACUERDO:

  1. `titulo`     -- que familia se NOMBRA a si misma (v6.familia)
  2. `articulado` -- que familia dicta el ARTICULADO cuando el fichero no se titula
                     (pasada 134, `134-M2`, aqui CABLEADO por primera vez)
  3. `concede`    -- si el fichero OTORGA algo (v6.concede)

🔑 Por que v7 no «arregla» a v6 y en cambio EMITE UNA BANDERA: cambiar `familia()` moveria
en silencio la semantica de celdas ya publicadas. `128-P1`: se mide y se NOMINA, no se adopta.
El consumidor decide; lo que v7 garantiza es que **nunca entrega un solo nombre cuando los dos
canales dicen cosas distintas**.

🔴 Lo que esto evita, medido por la 133 y la 134: publicar como MIT un fichero titulado
`CC BY-NC` que concede con la frase del MIT. Con v6 ese fichero sale con UN nombre. Con v7 sale
con DESACUERDO y no se publica ninguna celda.
"""
import os, re, json, glob, importlib.util, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

def _carga(nombre, alias):
    spec = importlib.util.spec_from_file_location(alias, os.path.join(AQUI, nombre))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

V6 = _carga("lector_concesion_v6.py", "V6")
ART = _carga("pasada134_articulado.py", "ART")

# --- FAMILIAS EQUIVALENTES: `BSD-3` (articulado) y `BSD-3-Clause` (titulo) son LA MISMA.
# 🔴 `134` comparaba con `fa.startswith(f6[:4])`, que hace equivalentes `GPL-3.0` y `GPL-2.0`
# (comparten `GPL-`) y por tanto CALLA un desacuerdo de VERSION. Aqui la equivalencia es
# explicita y la version cuenta.
def _norm(f):
    if f is None: return None
    f = f.upper().replace("_", "-")
    f = re.sub(r'^(BSD)-?([234])(-CLAUSE)?$', r'\1-\2', f)
    f = re.sub(r'^(A?L?GPL)-?([0-9])(\.0)?$', r'\1-\2', f)
    f = re.sub(r'-4\.0$|-4$', '', f)          # CC-BY-NC-4.0 == CC-BY-NC
    return f

def relacion(a, b):
    """Devuelve ACUERDO | REFINA | CONTRADICE entre dos nombres de familia.

    🔴 `135-D3` -- defecto de ESTA pasada, cazado por su propio recuento. La primera version
    devolvia un booleano y hacia CONTRADECIR a `GPL` con `GPL-3.0`, de modo que `135-P1` salio
    con **11 desacuerdos** donde hay **5**. El razonamiento estaba medio escrito: ya tenia
    «un canal callado no contradice» para `None`, y **un nombre de familia SIN VERSION es
    exactamente eso -- silencio sobre la version, no una afirmacion de version**. `GPL` frente
    a `GPL-3.0` no es un desacuerdo: es el articulado AÑADIENDO lo que el titulo no dijo.
    🔑 Y el error inverso es el de la 134, que comparaba con `fa.startswith(f6[:4])` y por tanto
    hacia equivalentes `GPL-3.0` y `GPL-2.0`: **CALLABA los desacuerdos de version**. Los dos
    fallos son el mismo malentendido por lados opuestos: una version ausente y una version
    distinta NO son el mismo caso, y ningun prefijo los distingue.
    """
    na, nb = _norm(a), _norm(b)
    if na is None or nb is None: return "ACUERDO"      # un canal callado no contradice
    if na == nb: return "ACUERDO"
    # prefijo de FAMILIA: `GPL` vs `GPL-3` -- el corto calla la version, no la niega.
    corto, largo = (na, nb) if len(na) < len(nb) else (nb, na)
    # 🔴 Segundo filo de `135-D3`, cazado por un control y no por los datos: una regla de
    # prefijo ESTRUCTURAL no distingue una VERSION de otra licencia cuyo nombre extiende al
    # primero. `MIT` -> `MIT-0` encaja en el prefijo y **NO es una version de MIT**: `MIT-0`
    # es MIT SIN la obligacion de atribuir, es decir MENOS obligaciones. Tratarlo de refinamiento
    # publicaria `MIT-0` donde el fichero dice MIT, que es error HACIA LO PERMISIVO -- la unica
    # direccion que a un estudio le cuesta dinero. Solo refinan los nombres de familia que
    # ADMITEN version/numero de clausula; `MIT` no tiene versiones.
    VERSIONABLES = ("GPL", "LGPL", "AGPL", "BSD", "CC-BY", "CDDL", "EPL", "MPL", "APACHE")
    if (largo.startswith(corto) and largo[len(corto):len(corto) + 1] in ("-", "")
            and corto in VERSIONABLES):
        return "REFINA"
    return "CONTRADICE"


def equivalentes(a, b):
    return relacion(a, b) != "CONTRADICE"


def lee(txt):
    """Devuelve (titulo, articulado, concede, DESACUERDO) + el porque de cada canal."""
    f_tit, via_tit = V6.familia(txt)
    f_art, via_art = ART.articulado(txt)
    ok, verbos, punt, niega = V6.concede(txt)
    rel = relacion(f_tit, f_art)
    desac = rel == "CONTRADICE"
    return {"titulo": f_tit, "via_titulo": via_tit,
            "articulado": f_art, "via_articulado": via_art,
            "concede": ok, "verbos": verbos, "punteros": punt, "niega": niega,
            "DESACUERDO": desac, "RELACION": rel,
            # el nombre PUBLICABLE: None si hay desacuerdo, si no el primero que hable
            # con REFINA se publica el NOMBRE MAS ESPECIFICO; con CONTRADICE no se publica nada
            "familia_publicable": None if desac else (
                (f_art if rel == "REFINA" and len(_norm(f_art) or "") > len(_norm(f_tit) or "")
                 else f_tit) or f_art),
            "bytes": len(txt.encode()),
            "cabecera": " · ".join([l.strip() for l in txt.splitlines() if l.strip()][:2])[:110]}


# ---------------------------------------------------------------- controles
CTRL_NC_MIT = """Creative Commons Attribution-NonCommercial 4.0 International

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction. The above copyright notice and this
permission notice shall be included in all copies.
"""

# 🔴 `135-D2`: la primera version de estos controles uso `V6.CTRL_MIT` como control POSITIVO
# del canal `articulado` y lo vio salir **`MIT-0`**. Parecia un defecto del articulado de la 134
# -- nombrar `MIT-0` (que NO obliga a atribuir) un MIT (que SI obliga) es error hacia lo
# permisivo, justo la clase que esta KB persigue. **Era FALSO.**
# `V6.CTRL_MIT` esta TRUNCADO en «...without restriction.» y **no contiene la clausula de
# atribucion**, porque se escribio para el canal `concede()`, al que esa clausula le da igual.
# Los tres MIT canonicos REALES del corpus (`spdx_license-list-data__main__text_MIT.txt`,
# `contentauth_c2pa-rs`, `sebastienrousseau_camt053`) salen **`MIT`** por el articulado.
# 🔑 **Una fixture de control del canal A no es control del canal B**: se recorto justo donde
# el canal A dejaba de mirar. Lo que lo cazo fue probar contra los textos REALES del corpus,
# no contra la fixture.
CTRL_MIT_COMPLETO = """MIT License

Copyright (c) 2026 Control

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software.

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
"""


def autotest():
    """Controles de v7. POSITIVOS Y NEGATIVOS juntos (`89-D2`: una asercion negativa
    sola no es un control -- al lado tiene que pasar algo positivo)."""
    casos = [
        # (nombre, texto, titulo_esp, articulado_esp, desacuerdo_esp)
        ("+ MIT completo",            CTRL_MIT_COMPLETO, "MIT",            "MIT", False),
        ("- MIT TRUNCADO (`135-D2`)",  V6.CTRL_MIT,      "MIT",            "MIT-0", True),
        ("+ NOTICE de Apache",         V6.CTRL_NOTICE,   "Apache-2.0",     None,  False),
        ("+ CC BY-NC-SA",              V6.CTRL_NCSA,     "CC-BY-NC-SA-4.0", None, False),
        ("🔴 titulo NC + cuerpo MIT",   CTRL_NC_MIT,      "CC-BY-NC-4.0",   "MIT", True),
    ]
    ok = True
    print("%-30s %-14s %-10s %-10s %s" % ("control v7", "titulo", "articulado", "desac", "veredicto"))
    for nom, txt, et, ea, ed in casos:
        r = lee(txt)
        bien = (r["titulo"] == et) and (r["articulado"] == ea) and (r["DESACUERDO"] == ed)
        ok = ok and bien
        print("%-30s %-14s %-10s %-10s %s" % (nom[:30], r["titulo"], r["articulado"],
                                              r["DESACUERDO"], "OK" if bien else "🔴 FALLA"))
    # control de la EQUIVALENCIA, en los dos sentidos
    eq = [(("BSD-3-Clause", "BSD-3"), "ACUERDO"), (("GPL-3.0", "GPL-2.0"), "CONTRADICE"),
          (("MIT", "MIT"), "ACUERDO"), (("AGPL-3.0", "GPL-3.0"), "CONTRADICE"),
          (("MIT", None), "ACUERDO"),
          # `135-D3`: version AUSENTE refina; version DISTINTA contradice
          (("GPL", "GPL-3.0"), "REFINA"), (("GPL-3.0", "GPL"), "REFINA"),
          (("LGPL", "LGPL-3.0"), "REFINA"), (("GPL", "AGPL-3.0"), "CONTRADICE"),
          (("MIT", "MIT-0"), "CONTRADICE")]
    for (a, b), esp in eq:
        got = relacion(a, b)
        bien = got == esp; ok = ok and bien
        print("%-30s %-14s %-10s %-10s %s" % ("eq(%s,%s)" % (a, b), "", "", got,
                                              "OK" if bien else "🔴 FALLA"))
    print("\nCONTROLES v7:", "PASAN" if ok else "🔴 NO PASAN")
    return ok


def cuerpos(incluir_135=True):
    d = {}
    for dd in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        if not incluir_135 and dd.endswith("135_cuerpos"): continue
        for f in sorted(os.listdir(dd)): d[f] = os.path.join(dd, f)
    return d


if __name__ == "__main__":
    if not (V6.autotest() and ART.controles() and autotest()):
        sys.exit("🔴 controles no pasan -- no se publica nada")
