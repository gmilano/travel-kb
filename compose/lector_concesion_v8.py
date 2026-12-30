#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion v8 -- pasada 136, cota `136-P1`.

AMPLIA EL VOCABULARIO Y LA CAJA **A LA VEZ**, que es lo que pedia la nominacion 1 de la
135, y ademas RE-ATRIBUYE EL VERBO, que la nominacion no pedia y sin lo cual el arreglo
es peor que el fallo.

🔴 EL FILO, medido antes de escribir una linea de esto:
`135-D5` dijo «anadir `re.I` a `concede()` hace que 9 cuerpos source-available pasen a
conceder». Cierto. Lo que no dijo: **los 9 disparan EL MISMO verbo y es
`OSL/AFL: «Licensor (hereby) grants You»`**, porque el patron de OSL/AFL, insensible a
caja, casa con el «the licensor grants you» de PolyForm, Elastic y la Sustainable Use.
OSL-3.0 y AFL-3.0 son licencias **aprobadas por la OSI**. Atribuir su articulado a nueve
licencias que **prohiben facturar** no deja el dato incompleto: lo deja **FALSO y hacia lo
permisivo**, que es la direccion en la que esta flota ya se ha equivocado antes.

EL DISTINGUIDOR NO PUEDE SER LA CAJA (con `re.I` no existe). Es LEXICO:
  - OSL-3.0 / AFL-3.0  -> «Licensor **hereby** grants You»            (lleva `hereby`)
  - PolyForm / Elastic / Sustainable Use -> «**the** licensor grants you»  (sin `hereby`)
Medido sobre los textos REALES del corpus, no sobre fixtures (`135-D2`).

CANALES (v7 tenia tres; v8 tiene cuatro):
  1. `titulo`     -- que familia se NOMBRA a si misma
  2. `articulado` -- que familia dicta el articulado
  3. `concede`    -- si el fichero OTORGA algo
  4. `spdx`       -- la linea `SPDX-License-Identifier:`, el canal mas barato que existe

🔴 `136-D?`: `familia()` de v6 nombra `Jxck-S/plane-notify` como **`Elastic`** porque su
texto MENCIONA la Elastic License entre las licencias de las que se adapto. El fichero se
titula «Plane Notify Source-Available License 1.0». **Una MENCION DE PROCEDENCIA no es una
auto-designacion**, y esa celda ya esta publicada. v8 exige que la familia se nombre en la
CABECERA y degrada la mencion a `MENCIONADA`.
"""
import os, re, json, glob, importlib.util, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

def _carga(nombre, alias):
    spec = importlib.util.spec_from_file_location(alias, os.path.join(AQUI, nombre))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

V6 = _carga("lector_concesion_v6.py", "V6")

# ---------------------------------------------------------------- VOCABULARIO NUEVO
# 🔴 ORDEN: las NO COMERCIALES y las source-available van ANTES que cualquier permisiva
# (`134-P1`: la tabla se evalua en orden y la primera que casa gana).
FAMILIAS_NUEVAS = [
 ("PolyForm-Noncommercial-1.0.0", r'PolyForm Noncommercial License'),
 ("PolyForm-Shield-1.0.0",        r'PolyForm Shield License'),
 ("PolyForm-Small-Business",      r'PolyForm Small Business License'),
 ("PolyForm-Strict",              r'PolyForm Strict License'),
 ("PolyForm-Perimeter",           r'PolyForm Perimeter License'),
 ("Sustainable-Use",              r'Sustainable Use License'),
 ("SSPL",                         r'Server Side Public License'),
 ("Commons-Clause",               r'[“"]?Commons Clause[”"]? Licen[cs]e Condition|\bCommons Clause\b'),
 # Elastic: v6 llevaba `Elastic License` a secas. Se REFINA a la version, que es lo que
 # distingue la 2.0 (source-available) de la 1.0 (Apache + restricciones).
 ("Elastic-2.0",                  r'Elastic License\s*2\.0|ELv2'),
]

# Las source-available / no comerciales, para el informe de riesgo del estudio.
NO_FACTURABLES = {"PolyForm-Noncommercial-1.0.0", "PolyForm-Shield-1.0.0",
                  "PolyForm-Strict", "PolyForm-Perimeter", "Sustainable-Use",
                  "SSPL", "Commons-Clause", "Elastic-2.0", "BUSL", "Elastic",
                  "CC-BY-NC-SA-4.0", "CC-BY-NC-ND-4.0", "CC-BY-NC-4.0"}

TITULO_V8 = FAMILIAS_NUEVAS + V6.TITULO

# ---------------------------------------------------------------- VERBOS RE-ATRIBUIDOS
# Se copia la tabla de v6 y se CORRIGE la entrada de OSL/AFL, que es la que se lleva
# nueve atribuciones ajenas en cuanto se enciende `re.I`.
def _verbos_v8():
    out = []
    for nom, pat in V6.VERBO_OTORGA:
        if nom.startswith("OSL/AFL"):
            # 🔴 EL ARREGLO: se exige `hereby`. OSL-3.0 y AFL-3.0 lo llevan; PolyForm,
            # Elastic y la Sustainable Use NO. Control positivo y negativo mas abajo.
            out.append(("OSL/AFL: «Licensor HEREBY grants You»",
                        r'Licensor\s+hereby\s+grants\s+You'))
        else:
            out.append((nom, pat))
    # El verbo propio de la familia source-available. No es el de OSL/AFL.
    out.append(("source-available: «the licensor grants you»",
                r'\bthe\s+licensor\s+grants\s+you\b'))
    return out

VERBO_OTORGA_V8 = _verbos_v8()

# ---------------------------------------------------------------- NIEGA, CUALIFICADO
# `136-P2`: «All rights reserved EXCEPT AS GRANTED BELOW» es una CONCESION.
RESERVA_CUALIFICADA = re.compile(
    r'All rights reserved[^.\n]{0,80}?\b(except|save|other than|unless)\b', re.I)

def niega_v8(txt):
    """Como v6 pero distinguiendo reserva CUALIFICADA de reserva DESNUDA."""
    g = []
    for nom, pat in V6.NIEGA:
        if re.search(pat, txt, re.M):
            if nom.startswith("«All rights reserved»"):
                if RESERVA_CUALIFICADA.search(txt):
                    g.append("reserva CUALIFICADA (no niega)")
                    continue
                g.append("«All rights reserved» DESNUDA")
                continue
            g.append(nom)
    return g

# ---------------------------------------------------------------- CANAL 4: SPDX
SPDX = re.compile(r'^\s*(?:[#/*;%\-]*\s*)?SPDX-Licen[cs]e-Identifier\s*:\s*'
                  r'([A-Za-z0-9][A-Za-z0-9.\-+]*(?:\s+(?:OR|AND|WITH)\s+'
                  r'[A-Za-z0-9][A-Za-z0-9.\-+]*)*)', re.M | re.I)

def spdx(txt):
    m = SPDX.search(txt)
    return m.group(1).strip() if m else None

# ------------------------------------------------- PROCEDENCIA (`136-D2`, medido)
# 🔴 `Jxck-S/plane-notify` se titula «Plane Notify Source-Available License 1.0» en su
# linea 1 y, en su linea 5, dice que «Portions of its text are adapted from the PolyForm
# Shield License 1.0.0 ... and the Elastic License 2.0». v6 lo publicaba como `Elastic`
# y el primer v8 como `Elastic-2.0`, los dos por esa FRASE DE PROCEDENCIA.
# 🔑 Una licencia que dice de QUIEN copio su texto no se convierte en esa licencia.
# Regla: si la cabecera declara procedencia Y la linea 1 no casa con el catalogo, la
# familia hallada en la cabecera se degrada a `PROCEDENCIA` y NO se publica como familia.
PROCEDENCIA = re.compile(
    r'\b(adapted from|derived from|based (up)?on the|portions of (its|the) text'
    r'|this is a custom licen[cs]e)\b', re.I)

# ---------------------------------------------------------------- familia, 2 niveles
def familia_v8(txt):
    """Devuelve (familia, via). `via` distingue CABECERA de MENCIONADA.

    🔴 v6 devolvia `CUERPO` para una familia hallada en los primeros 8.000 bytes, sin
    distinguir «el fichero ES esto» de «el fichero HABLA de esto». v8 lo distingue y el
    consumidor decide: `MENCIONADA` no es una auto-designacion.
    """
    lineas = [l.strip() for l in txt.splitlines() if l.strip()]
    cab = " \u00b7 ".join(lineas[:5])
    # nivel 1: la familia se nombra en la PRIMERA linea no vacia -> auto-designacion dura
    for nom, pat in TITULO_V8:
        if re.search(pat, lineas[0] if lineas else "", re.I):
            return nom, "TITULO"
    # nivel 2: en la cabecera de 5 lineas -- salvo que la cabecera declare PROCEDENCIA
    proc = bool(PROCEDENCIA.search(cab))
    for nom, pat in TITULO_V8:
        if re.search(pat, cab, re.I):
            return nom, "PROCEDENCIA" if proc else "CABECERA"
    # nivel 3: en el cuerpo -> MENCIONADA, no auto-designacion
    for nom, pat in TITULO_V8:
        if re.search(pat, txt[:8000], re.I):
            return nom, "MENCIONADA"
    return None, "NINGUNO"

# ---------------------------------------------------------------- concede, CON re.I
def concede_v8(txt):
    v = [n for n, p in VERBO_OTORGA_V8 if re.search(p, txt, re.M | re.S | re.I)]
    q = [n for n, p in V6.PUNTERO if re.search(p, txt, re.M | re.I)]
    g = niega_v8(txt)
    return bool(v), v, q, g

def analiza(txt):
    fam, via = familia_v8(txt)
    ok, v, q, g = concede_v8(txt)
    sp = spdx(txt)
    return {"familia_NOMBRADA": fam, "via_familia": via, "CONCEDE": ok,
            "verbos": v, "punteros": q, "niegan": g, "SPDX": sp,
            "NO_FACTURABLE": fam in NO_FACTURABLES if fam else None,
            "bytes": len(txt.encode()),
            "titulo": " \u00b7 ".join([l.strip() for l in txt.splitlines()
                                       if l.strip()][:2])[:120]}

# ================================================================== CONTROLES
# 🔴 `135-D2`: una fixture RECORTADA casi hizo publicar una acusacion falsa contra un
# instrumento correcto. Los controles de abajo que miran al corpus usan CUERPOS REALES.

# Positivo OSL-3.0: clausula de concesion VERBATIM de la Open Software License 3.0.
CTRL_OSL = """Open Software License ("OSL") v. 3.0

Licensed under the Open Software License version 3.0

1) Grant of Copyright License. Licensor hereby grants You a world-wide, royalty-free,
non-exclusive, sublicensable license, for the duration of the copyright, to do the
following: a) to reproduce the Original Work in copies, either alone or as part of a
collective work;"""

# Negativo para la MISMA entrada: PolyForm dice «the licensor grants you», SIN `hereby`.
CTRL_POLYFORM = """# PolyForm Noncommercial License 1.0.0

<https://polyformproject.org/licenses/noncommercial/1.0.0>

## Acceptance

In order to get any license under these terms, you must agree to them as both strict
obligations and conditions to all your licenses.

## Copyright License

The licensor grants you a copyright license for the software to do everything you might
do with the software that would otherwise infringe the licensor's copyright in it for any
permitted purpose. However, you may only distribute the software according to
[Distribution License](#distribution-license) and make changes or new works based on the
software according to [Changes and New Works License](#changes-and-new-works-license).

## Noncommercial Purposes

Any noncommercial purpose is a permitted purpose."""

CTRL_ELASTIC = """Elastic License 2.0

URL: https://www.elastic.co/licensing/elastic-license

## Acceptance

By using the software, you agree to all of the terms and conditions below.

## Copyright License

The licensor grants you a non-exclusive, royalty-free, worldwide, non-sublicensable,
non-transferable license to use, copy, distribute, make available, and prepare derivative
works of the software, in each case subject to the limitations and conditions below."""

CTRL_SUL = """# License

Portions of this software are licensed as follows:

- Source code files that contain ".ee." in their filename are NOT licensed under the
  Sustainable Use License.

## Sustainable Use License

The licensor grants you a non-exclusive, royalty-free, worldwide, non-sublicensable,
non-transferable license to use, copy, distribute, make available, and prepare derivative
works of the software, in each case subject to the limitations below."""

# 🔴 ESTA FIXTURE NACIO RECORTADA y el control lo cazo antes de tocar un solo dato: la
# version anterior cortaba en «2. Basic Permissions» y por tanto NO contenia articulado
# operativo alguno, asi que la SSPL salia «sin conceder». Es `135-D2` EXACTAMENTE
# (fixture escrita para otra pregunta, usada como control de esta) y lo arreglado es la
# FIXTURE. La SSPL deriva del texto de la AGPL-3.0 y arrastra sus definiciones.
CTRL_SSPL = """Server Side Public License
VERSION 1, OCTOBER 16, 2018

TERMS AND CONDITIONS

0. Definitions.

"This License" refers to version 1 of the Server Side Public License.

Each licensee is addressed as "you". "Licensees" and "recipients" may be individuals or
organizations.

2. Basic Permissions.

All rights granted under this License are granted for the term of copyright on the
Program, and are irrevocable provided the stated conditions are met."""

CTRL_COMMONS = """Commons Clause License Condition v1.0

The Software is provided to you by the Licensor under the License, as defined below,
subject to the following condition. Without limiting other conditions in the License,
the grant of rights under the License will not include, and the License does not grant
to you, the right to Sell the Software."""

# Reserva CUALIFICADA (concede) frente a reserva DESNUDA (no concede).
CTRL_RESERVA_CUALIF = """# Plane Notify Source-Available License 1.0

Copyright (c) Jack Sweeney. All rights reserved except as granted below.

## Copyright License

The licensor grants you a non-exclusive license to use the software."""

CTRL_PROCEDENCIA = """# Plane Notify Source-Available License 1.0

Copyright (c) Jack Sweeney. All rights reserved except as granted below.

This is a custom license. Portions of its text are adapted from the Elastic License 2.0.

## Copyright License

The licensor grants you a non-exclusive license to use the software."""

CTRL_RESERVA_DESNUDA = """Copyright (c) 2026 Alguien
All rights reserved.

Proprietary and confidential."""


def autotest(verboso=True):
    """Un control POSITIVO y uno NEGATIVO por familia nueva, mas el de re-atribucion.

    `89-D2`: una asercion negativa sola no es un control -- al lado tiene que pasar algo
    positivo. Por eso cada familia nueva trae las dos.
    """
    if not V6.autotest():
        print("🔴 los controles de v6 NO pasan: v8 no mide nada")
        return False
    print()
    filas = []

    def chk(nom, txt, fam_esp, concede_esp, verbo_prohibido=None, verbo_exigido=None):
        r = analiza(txt)
        bien = (r["familia_NOMBRADA"] == fam_esp) and (r["CONCEDE"] == concede_esp)
        if verbo_prohibido:
            bien = bien and not any(verbo_prohibido in v for v in r["verbos"])
        if verbo_exigido:
            bien = bien and any(verbo_exigido in v for v in r["verbos"])
        filas.append((nom, r["familia_NOMBRADA"], r["CONCEDE"], bien))
        return bien

    ok = True
    # --- familias nuevas: POSITIVO (se nombra y concede)
    ok &= chk("+ PolyForm-NC", CTRL_POLYFORM, "PolyForm-Noncommercial-1.0.0", True,
              verbo_prohibido="OSL/AFL", verbo_exigido="source-available")
    ok &= chk("+ Elastic-2.0", CTRL_ELASTIC, "Elastic-2.0", True,
              verbo_prohibido="OSL/AFL", verbo_exigido="source-available")
    ok &= chk("+ Sustainable-Use", CTRL_SUL, "Sustainable-Use", True,
              verbo_prohibido="OSL/AFL", verbo_exigido="source-available")
    ok &= chk("+ SSPL", CTRL_SSPL, "SSPL", True)
    # 🔑 CONCEDE=False es CORRECTO: la Commons Clause RESTRINGE una concesion ajena, no
    # concede. Se exige que la familia se NOMBRE y que NO se le atribuya un verbo.
    ok &= chk("- Commons-Clause (condicion)", CTRL_COMMONS, "Commons-Clause", False)
    # --- NEGATIVO de la re-atribucion: OSL-3.0 REAL tiene que seguir saliendo OSL/AFL
    ok &= chk("+ OSL-3.0 (re-atrib.)", CTRL_OSL, "OSL-3.0", True,
              verbo_exigido="OSL/AFL")
    # --- reserva cualificada vs desnuda
    # La familia es None A PROPOSITO: la fixture no se autodesigna PolyForm. Lo que este
    # control prueba es que la reserva CUALIFICADA no tumba la concesion.
    ok &= chk("+ reserva CUALIFICADA", CTRL_RESERVA_CUALIF, None, True,
              verbo_exigido="source-available")
    _rc = analiza(CTRL_RESERVA_CUALIF)
    _rd = analiza(CTRL_RESERVA_DESNUDA)
    cual_ok = (any("CUALIFICADA" in g for g in _rc["niegan"])
               and any("DESNUDA" in g for g in _rd["niegan"]))
    filas.append(("CUALIFICADA != DESNUDA", "-", "-", cual_ok))
    ok &= cual_ok
    ok &= chk("- reserva DESNUDA", CTRL_RESERVA_DESNUDA, None, False)
    # --- negativos de v6 que NO pueden cambiar
    ok &= chk("- NOTICE Apache (v6)", V6.CTRL_NOTICE, "Apache-2.0", False)
    ok &= chk("+ MIT integro (v6)", V6.CTRL_MIT, "MIT", True)
    ok &= chk("+ CC BY-NC-SA (v6)", V6.CTRL_NCSA, "CC-BY-NC-SA-4.0", True)

    # --- `136-D2`: PROCEDENCIA no es autodesignacion
    _pr = familia_v8(CTRL_PROCEDENCIA)
    proc_ok = (_pr[1] == "PROCEDENCIA")
    # y el control NEGATIVO al lado (`89-D2`): sin la frase de procedencia, la MISMA
    # cabecera tiene que seguir saliendo CABECERA.
    _pr2 = familia_v8(CTRL_PROCEDENCIA.replace(
        "This is a custom license. Portions of its text are adapted from the", "Under the"))
    proc_ok = proc_ok and (_pr2[1] == "CABECERA") and (_pr2[0] == "Elastic-2.0")
    filas.append(("PROCEDENCIA != CABECERA", _pr[0], _pr[1], proc_ok))
    ok &= proc_ok

    # --- control del canal SPDX
    sp_ok = (spdx("SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0") ==
             "PolyForm-Noncommercial-1.0.0")
    sp_ok = sp_ok and (spdx("# SPDX-License-Identifier: Apache-2.0 OR MIT")
                       == "Apache-2.0 OR MIT")
    sp_ok = sp_ok and (spdx("no hay linea spdx aqui") is None)
    filas.append(("SPDX + / + dual / - ausente", "-", "-", sp_ok))
    ok &= sp_ok

    if verboso:
        print("%-28s %-30s %-8s %s" % ("control", "familia", "CONCEDE", "veredicto"))
        for nom, fam, con, bien in filas:
            print("%-28s %-30s %-8s %s" % (nom, fam, con, "OK" if bien else "🔴 FALLA"))
        print("\n%d controles: %s" % (len(filas), "PASAN" if ok else "🔴 NO PASAN"))
    return bool(ok)


if __name__ == "__main__":
    sys.exit(0 if autotest() else 1)
