#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Brazo F = brazo E + LA VERSION DE LAS FAMILIAS GNU / EUPL / BSD (nominacion 2 de la 184).

La 184 midio que el brazo E DEGRADARIA 24 de las 32 celdas que tocaria, y la causa raiz
es siempre la misma: E resuelve GPL / LGPL / AGPL / EUPL / BSD casando el NOMBRE DE LA
FAMILIA y no lee la LINEA DE VERSION que viene justo debajo, exactamente como hacia con
la MPL antes de la regla `E4`.

El arreglo es el de `E4`, generalizado: leer la version de SU PROPIA LINEA.

  GNU:  'GNU [LESSER|AFFERO] GENERAL PUBLIC LICENSE\\n   Version 3, 29 June 2007'
  EUPL: 'European Union Public Licence v. 1.2'
  BSD:  el numero de clausulas (2 / 3 / 4), que no es una version pero ocupa su lugar
        en el identificador SPDX.

🔴 LIMITE DECLARADO: `normaliza()` de `celdas184c.py` colapsa `BSD-N-Clause` -> `BSD` en
LOS DOS LADOS de la comparacion, asi que el recuento de clausulas NO puede puntuar en esta
metrica. Se emite igualmente porque es el identificador correcto, pero NO se le atribuye
ninguna mejora: el aparato de medida lo neutraliza. Cambiar `normaliza()` cambiaria la
linea base de la 184 y la comparacion dejaria de ser un experimento de UNA variable.
"""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D183 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'p183-oro'))
sys.path.insert(0, D183)
import clasifica183e as E

# F1 -- las tres familias GNU, con la version leida de SU PROPIA LINEA
GNU_VER = re.compile(
    r'GNU\s+(LESSER\s+|AFFERO\s+)?GENERAL\s+PUBLIC\s+LICENSE'
    r'[\s\S]{0,120}?Version\s+(\d)(?:\.(\d))?', re.I)
# F2 -- EUPL: 'European Union Public Licence v. 1.2' / 'EUPL v1.2' / 'EUPL-1.2'
EUPL_VER = re.compile(
    r'(?:European\s+Union\s+Public\s+Licence|EUPL)'
    r'[\s\S]{0,40}?v?\.?\s*(\d\.\d)', re.I)
# F3 -- BSD por RECUENTO DE CLAUSULAS
BSD_TIT = re.compile(r'\bBSD\b|Redistribution and use in source and binary forms', re.I)
C_ADV  = re.compile(r'All advertising materials mentioning features', re.I)
C_ENDO = re.compile(r'Neither the name of|may not be used to endorse or promote', re.I)
C_BIN  = re.compile(r'Redistributions in binary form', re.I)


def gnu(t):
    m = GNU_VER.search(t)
    if not m:
        return None
    fam = 'GPL'
    if m.group(1):
        fam = 'LGPL' if m.group(1).strip().upper() == 'LESSER' else 'AGPL'
    mayor, menor = m.group(2), m.group(3) or '0'
    return f'{fam}-{mayor}.{menor}'


def eupl(t):
    m = EUPL_VER.search(t)
    return f'EUPL-{m.group(1)}' if m else None


def bsd(t):
    if not BSD_TIT.search(t):
        return None
    n = 1 + (1 if C_BIN.search(t) else 0) + (1 if C_ADV.search(t) else 0) + (1 if C_ENDO.search(t) else 0)
    return f'BSD-{n}-Clause' if n >= 2 else 'BSD'


def clasifica(t):
    ident, razon = E.clasifica(t)
    # solo se interviene cuando E devolvio un TOKEN DE FAMILIA PELADO de estas familias.
    # Si E ya trajo version, no se toca: el arreglo no debe poder romper un acierto.
    if ident in ('GPL-3.0', 'GPL-2.0', 'AGPL-3.0', 'LGPL', 'EUPL', 'BSD'):
        fam = ident.split('-')[0]
        if fam in ('GPL', 'AGPL', 'LGPL'):
            v = gnu(t)
            if v:
                return v, f'F1: version leida de su propia linea -> {v}'
        elif fam == 'EUPL':
            v = eupl(t)
            if v:
                return v, f'F2: version de la linea EUPL -> {v}'
        elif fam == 'BSD':
            v = bsd(t)
            if v:
                return v, f'F3: recuento de clausulas -> {v}'
    return ident, razon
