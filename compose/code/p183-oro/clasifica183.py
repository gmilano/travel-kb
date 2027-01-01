#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""183-P4 -- brazo D = brazo C (clasifica182.py) + LAS TRES CORRECCIONES de 182-D3/182-D4.

Cambios respecto del brazo C, y SOLO estos tres:
  D1. SPDX **solo si esta en la CABECERA**, y ademas se RESUELVE a familia en vez de
      emitir la etiqueta procedimental 'SPDX-expr'. Un SPDX en mitad del cuerpo NO pisa
      un titulo canonico correcto en cabecera (182-D3).
  D2. W3C y el aviso GNU se prueban ANTES que la frase de cuerpo de BSD
      ('Redistribution and use in source and binary forms'), porque esa frase aparece
      dentro de licencias que no son BSD (182-D4 / Patron 445).
  D3. Clase PRIVATIVA que distingue el 'All rights reserved' del PREAMBULO BSD del de un
      EULA, por la senal discriminante MEDIDA: 'End User Licence' / 'portfolio purposes
      only' / 'Proprietary' / 'CONFIDENTIAL' (182-D4).

CORRECCIONES ANADIDAS TRAS MEDIR QUE D2 NO LLEGABA A DISPARAR (183-D1):
  D2bis. GUARDA DE MENCION SECUNDARIA **en la CABECERA**. `Patron 445` se escribio para el
      cuerpo ("la compatibilidad mete la familia ajena en el cuerpo"), pero la familia ajena
      tambien entra en la CABECERA cuando el proyecto INCORPORA obra de terceros. Medido en
      `wiedehopf/readsb`: la linea 1 concede GPL v3 y la linea 16 -- dentro de la cabecera --
      dice "BSD-style license, reproduced below" refiriendose a obra incorporada. Una mencion
      de familia precedida de lenguaje de incorporacion NO es la concesion de este fichero.
  D4. Titulo `MIT-0` ('MIT No Attribution'), que no existia en TITULOS y hacia que
      `tsegers/opendeco` cayera al MIT de cuerpo.
  D5. Ambito por prosa inglesa con sujeto partido ('All Reports ... are licensed ... All tests
      ... are licensed'), medido en `w3c/baggage`.
"""
import re, sys
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0] if '/' in sys.argv[0] else '.')
from clasifica182 import (AMBITO, TITULOS, PLANTILLA, PROPIETARIA_ES, PROPIETARIA,
                          AVISO, cabecera, version_gpl)

SPDX = re.compile(r'SPDX-License-Identifier:\s*\(?([^\n)]+)', re.I)

# D1: mapa SPDX -> familia de esta KB
SPDX_FAM = [
    (r'^MIT-0|MIT No Attribution', 'MIT-0'), (r'^MIT\b', 'MIT'),
    (r'^Apache-2\.0', 'Apache-2.0'), (r'^AGPL-3\.0', 'AGPL-3.0'),
    (r'^LGPL', 'LGPL'), (r'^GPL-3\.0', 'GPL-3.0'), (r'^GPL-2\.0', 'GPL-2.0'),
    (r'^MPL-2\.0', 'MPL-2.0'), (r'^MPL-1\.1', 'MPL-1.1'),
    (r'^BSD', 'BSD'), (r'^ISC', 'ISC'), (r'^EUPL', 'EUPL'),
    (r'PolyForm-Noncommercial', 'PolyForm-NC'),
    (r'^CC0-1\.0', 'CC0-1.0'), (r'^CC-BY-NC-SA', 'CC-BY-NC-SA-4.0'),
    (r'^CC-BY-NC', 'CC-BY-NC'), (r'^CC-BY-SA', 'CC-BY-SA'), (r'^CC-BY', 'CC-BY'),
    (r'^Unlicense', 'Unlicense'), (r'^ODbL', 'ODbL-1.0'),
]

# D2: estas dos van ANTES que la frase de cuerpo de BSD
CUERPO_ANTES_DE_BSD = [
    ('W3C',     r'W3C (Software|Document)|w3\.org/Consortium/Legal'),
    ('AVISO-GNU', r'GNU General Public License|GNU GPL|GPL,? ?v?3'),
]
CUERPO_RESTO = [
    ('MIT',        r'Permission is hereby granted, free of charge'),
    ('BSD',        r'Redistribution and use in source and binary forms'),
    ('Apache-2.0', r'apache\.org/licenses/LICENSE-2\.0'),
    ('Unlicense',  r'This is free and unencumbered software'),
    ('n8n-SUL',    r'Sustainable Use License'),
    ('USGov-PD',   r'not subject to copyright in the United States'),
]

# D2bis: lenguaje que marca una mencion de familia como SECUNDARIA (obra incorporada)
INCORPORA = re.compile(
    r'(incorporates work|reproduced below|released under a|derived from|'
    r'portions (of|are)|third[- ]party|bundled|vendored)', re.I)

# D5: ambito declarado en prosa inglesa con sujeto partido
AMBITO_PROSA = re.compile(
    r'All\s+\w+\s+in\s+this\s+Repository\s+are\s+licensed[\s\S]{0,400}?'
    r'All\s+\w+\s+in\s+this\s+Repository\s+are\s+licensed', re.I)

# D3: senal discriminante de EULA, medida en 182-D4
EULA = re.compile(r'End User Licen[cs]e|portfolio purposes only|'
                  r'\bProprietary\b|CONFIDENTIAL', re.I)

# 183-D2: no conceder NADA no es lo mismo que conceder bajo EULA privativo.
SIN_CONCESION = re.compile(
    r'demonstration and educational purposes only|no licen[cs]e is granted|'
    r'for (reference|informational) purposes only', re.I)

def spdx_a_familia(expr):
    e = expr.strip()
    if re.search(r'\b(OR|AND)\b', e):
        return 'MULTI', 'SPDX compuesto: ' + e[:48]
    for pat, fam in SPDX_FAM:
        if re.search(pat, e, re.I):
            return fam, 'SPDX en cabecera: ' + e[:48]
    return 'SPDX-expr', 'SPDX no mapeado: ' + e[:48]

def clasifica(t):
    cab = cabecera(t)
    for nom, pat in AMBITO:
        m = re.search(pat, t, re.I | re.M)
        if m:
            return nom, m.group(0)[:70].replace('\n', ' ')
    m = PLANTILLA.search(t)
    if m:
        return 'PLANTILLA', m.group(0).strip()
    # D1: SPDX SOLO en cabecera, y resuelto a familia
    m = SPDX.search(cab)
    if m:
        return spdx_a_familia(m.group(1))
    # D5: dos concesiones con AMBITO distinto declaradas en prosa
    m = AMBITO_PROSA.search(t)
    if m:
        return 'MULTI', 'ambito por prosa: ' + re.sub(r'\s+', ' ', m.group(0))[:52]
    # D4: MIT-0 antes que MIT
    if re.search(r'MIT No Attribution', cab, re.I):
        return 'MIT-0', 'MIT No Attribution'
    for nom, pat in TITULOS:
        m = re.search(pat, cab, re.I | re.M)
        if m:
            # D2bis: descartar la mencion SECUNDARIA (obra incorporada de terceros)
            ini = max(0, m.start() - 140)
            if INCORPORA.search(cab[ini:m.start()]):
                continue
            if nom == 'GPL-3.0':
                return version_gpl(t), m.group(0)[:70].replace('\n', ' ')
            return nom, m.group(0)[:70].replace('\n', ' ')
    # D2: W3C y aviso GNU ANTES que la frase de cuerpo de BSD
    for nom, pat in CUERPO_ANTES_DE_BSD:
        m = re.search(pat, t, re.I | re.M)
        if m:
            if nom == 'AVISO-GNU':
                return version_gpl(t), m.group(0)[:70].replace('\n', ' ')
            return nom, m.group(0)[:70].replace('\n', ' ')
    for nom, pat in CUERPO_RESTO:
        m = re.search(pat, t, re.I | re.M)
        if m:
            return nom, m.group(0)[:70].replace('\n', ' ')
    # 183-D2: la ausencia de concesion se nombra antes que la reserva de derechos
    m = SIN_CONCESION.search(t)
    if m:
        return 'SIN-CONCESION', m.group(0)[:70]
    # D3: EULA antes que el aviso suelto de copyright
    m = EULA.search(t)
    if m:
        return 'PROPIETARIA', m.group(0)[:70]
    m = PROPIETARIA_ES.search(t)
    if m:
        return 'PROPIETARIA-es', m.group(0)[:70]
    if AVISO.search(t):
        return 'AVISO-COPYRIGHT', 'Copyright'
    return 'UNKNOWN', ''
