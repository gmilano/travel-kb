#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""182-P1 -- clasificador ARREGLADO (brazo B del sobre).

ESCRITO ANTES DE ABRIR NINGUN CUERPO INTEGRO (control declarado en el sobre).
Su contenido sale SOLO de:
  - `Patron 440`: la familia se resuelve por CABECERA o por RECUENTO, nunca por la
    presencia de la cadena en el cuerpo. grep -c 'Affero' == 3 => referencia cruzada
    del par. 13 de una GPL-3.0;  >= 17 => concesion AGPL de verdad.
  - nominacion 3 de la pasada 181: probar POR-FICHERO y DOS-LICENCIAS *antes* que
    las familias simples.
  - `89-D3` de retail: resolver la familia NOMBRADA primero.

NO se ha mirado ningun cuerpo para ajustar estos patrones. Si falla, falla.
"""
import re

# --- 1. ambito: se prueba ANTES que cualquier familia simple (nominacion 3) -------------
AMBITO = [
    ('DOS-LICENCIAS',  r'usa due licenze|due licenze|dos licencias|duas licen[cç]as|^#+\s*Licenses\b|dual[- ]licen[sc]ed'),
    ('POR-FICHERO',    r'All files with exception|with exception of those listed below|per-file|file[- ]by[- ]file'),
    ('ACUERDO-CLICK',  r'you agree to the terms|must agree to the following terms|By using, downloading, or installing'),
]

# --- 2. cabecera: titulo canonico de la familia NOMBRADA --------------------------------
#     Se busca en la CABECERA (primeras lineas no vacias), no en el cuerpo entero.
TITULOS = [
    ('AGPL-3.0',   r'GNU AFFERO GENERAL PUBLIC LICENSE'),
    ('LGPL',       r'GNU LESSER GENERAL PUBLIC LICENSE'),
    ('GPL-3.0',    r'GNU GENERAL PUBLIC LICENSE'),      # la version se afina abajo
    ('Apache-2.0', r'Apache License'),
    ('MPL-2.0',    r'Mozilla Public License'),
    ('MIT',        r'\bMIT License\b'),
    ('BSD',        r'\bBSD\b.{0,24}License|\bBSD\b\s*$'),
    ('ISC',        r'\bISC License\b'),
    ('EUPL',       r'European Union Public Licence'),
    ('PolyForm-NC',r'PolyForm Noncommercial'),
    ('CC-BY-NC',   r'Attribution-NonCommercial'),
    ('CC-BY-SA',   r'Attribution-ShareAlike'),
    ('CC0-1.0',    r'CC0 1\.0|Creative Commons Zero'),
    ('CC-BY',      r'Creative Commons Attribution'),
    ('OFL',        r'SIL OPEN FONT LICENSE'),
    ('Unlicense',  r'\bUnlicense\b'),
]

SPDX = re.compile(r'SPDX-License-Identifier:\s*\(?([^\n)]+)', re.I)
PLANTILLA = re.compile(r'^\s*(YEAR|COPYRIGHT HOLDER)\s*:', re.M)

# --- 3. cuerpo, solo para familias sin titulo propio ------------------------------------
CUERPO = [
    ('MIT',        r'Permission is hereby granted, free of charge'),
    ('BSD',        r'Redistribution and use in source and binary forms'),
    ('Apache-2.0', r'apache\.org/licenses/LICENSE-2\.0'),
    ('Unlicense',  r'This is free and unencumbered software'),
    ('n8n-SUL',    r'Sustainable Use License'),
    ('USGov-PD',   r'not subject to copyright in the United States'),
    ('W3C',        r'W3C (Software|Document)|w3\.org/Consortium/Legal'),
]

PROPIETARIA_ES = re.compile(
    r'PROPIETARI[OA]|TODOS LOS DERECHOS RESERVADOS|Licencia P[uú]blica General|Licen[cç]a P[uú]blica Geral', re.I)
PROPIETARIA = re.compile(r'\bProprietary\b|CONFIDENTIAL', re.I)
AVISO = re.compile(r'^\s*(\ufeff)?Copyright\b', re.M)


def cabecera(t, n=12):
    """Primeras n lineas NO VACIAS. Patron 440, forma 1."""
    out = []
    for ln in t.splitlines():
        if ln.strip():
            out.append(ln.strip())
            if len(out) >= n:
                break
    return '\n'.join(out)


def version_gpl(t):
    """Patron 440, forma 2: el RECUENTO discrimina, no la presencia."""
    afferos = len(re.findall(r'Affero', t, re.I))
    if afferos >= 17:
        return 'AGPL-3.0'
    if re.search(r'Version 3', t[:4000], re.I):
        return 'GPL-3.0'
    if re.search(r'Version 2', t[:4000], re.I):
        return 'GPL-2.0'
    return 'GPL-3.0'


def clasifica(t):
    """Devuelve (familia, evidencia). Orden: ambito -> SPDX -> cabecera -> cuerpo."""
    # 1. ambito, antes que las familias simples
    for nom, pat in AMBITO:
        m = re.search(pat, t, re.I | re.M)
        if m:
            return nom, m.group(0)[:70].replace('\n', ' ')
    # 2. plantilla de GitHub: no es una concesion
    m = PLANTILLA.search(t)
    if m:
        return 'PLANTILLA', m.group(0).strip()
    # 3. expresion SPDX explicita
    m = SPDX.search(t)
    if m:
        return 'SPDX-expr', ('SPDX-License-Identifier: ' + m.group(1).strip())[:70]
    # 4. CABECERA (Patron 440 forma 1)
    cab = cabecera(t)
    for nom, pat in TITULOS:
        m = re.search(pat, cab, re.I | re.M)
        if m:
            if nom in ('GPL-3.0', 'AGPL-3.0'):
                # el titulo AGPL en cabecera ya es nombrado; la GPL se afina por RECUENTO
                if nom == 'GPL-3.0':
                    return version_gpl(t), m.group(0)[:70].replace('\n', ' ')
                return nom, m.group(0)[:70].replace('\n', ' ')
            return nom, m.group(0)[:70].replace('\n', ' ')
    # 5. cuerpo, solo familias sin titulo propio
    for nom, pat in CUERPO:
        m = re.search(pat, t, re.I | re.M)
        if m:
            if nom == 'GPL-3.0':
                return version_gpl(t), m.group(0)[:70].replace('\n', ' ')
            return nom, m.group(0)[:70].replace('\n', ' ')
    # 6. GPL por aviso suelto, con el recuento decidiendo la rama
    if re.search(r'GNU General Public License|GNU GPL|GPL,? ?v?3', t, re.I):
        return version_gpl(t), 'aviso GNU GPL sin titulo canonico'
    # 7. reserva de derechos, en es/pt primero (nominacion 2 de retail)
    m = PROPIETARIA_ES.search(t)
    if m:
        return 'PROPIETARIA-es', m.group(0)[:70]
    m = PROPIETARIA.search(t)
    if m:
        return 'PROPIETARIA', m.group(0)[:70]
    if AVISO.search(t):
        return 'AVISO-COPYRIGHT', 'Copyright'
    return 'UNKNOWN', ''
