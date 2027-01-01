#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Brazo E = brazo D + EL ARREGLO DE COMPOSICION que compro la refutacion de 183-P3.

`183-P3` quedo REFUTADA: el acuerdo de los tres brazos NO es evidencia de acierto
(35 de 42). 6 de los 7 fallos comparten UN mecanismo: los tres brazos resuelven la
licencia casando UN SOLO token de familia y no leen los ELEMENTOS ni la VERSION que
vienen detras. Una licencia Creative Commons es un identificador COMPUESTO
(BY / NC / SA / ND + version + port) y la MPL esta versionada con terminos que no son
equivalentes. Un token unico no puede representar un identificador compuesto.

Esto NO es `Patron 449` (cardinalidad = varias licencias en un fichero). Es el eje
perpendicular: UNA licencia hecha de VARIOS elementos.
"""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import clasifica183 as D
from clasifica182 import cabecera

# 183-D3: 'Attribution' A SECAS es un sustantivo ingles corriente en texto de licencia
# (Apache-2.0 tiene una seccion de atribucion, MIT-0 se llama 'MIT No Attribution').
# Un test de PRESENCIA construido sobre el nombre de un ELEMENTO casa con toda licencia
# que use esa palabra. Exigir contexto de identificador CC de verdad:
CC_PRESENTE = re.compile(
    r'Creative Commons|\bCC[ -]?BY\b|\bCC0\b|'
    r'Attribution[- ](NonCommercial|ShareAlike|NoDeriv)|'
    r'Attribution\s+\d\.\d\s+(International|Unported|Generic)', re.I)
# y no dejar que secuestre una familia ya titulada en cabecera
TITULO_NO_CC = re.compile(
    r'PolyForm|Apache License|MIT No Attribution|\bMIT License\b|'
    r'GNU (GENERAL|LESSER|AFFERO)|Mozilla Public License|BSD', re.I)
CC0 = re.compile(r'\bCC0\b|Creative Commons Zero|public domain dedication', re.I)
VERSION_CC = re.compile(r'(\d\.\d)\s*(International|Unported|Generic)?', re.I)
MPL_VER = re.compile(r'Mozilla Public License[\s\S]{0,40}?Version\s+(\d\.\d)', re.I)
# ambito por prosa castellana: "se publican por separado bajo licencia X: ver Y"
AMBITO_ES = re.compile(r'se publican por separado\s+bajo licencia|por separado bajo licencia', re.I)


def cc_compuesto(t):
    """Construye el identificador CC a partir de sus ELEMENTOS, no de un token."""
    cab = cabecera(t, 24)
    zona = cab if CC_PRESENTE.search(cab) else t[:3000]
    elems = []
    if re.search(r'Attribution', zona, re.I):                       elems.append('BY')
    if re.search(r'NonCommercial|Non-Commercial', zona, re.I):      elems.append('NC')
    if re.search(r'ShareAlike|Share-Alike', zona, re.I):            elems.append('SA')
    if re.search(r'NoDerivatives|NoDerivs', zona, re.I):            elems.append('ND')
    if not elems:
        return None
    m = VERSION_CC.search(zona)
    ver = m.group(1) if m else None
    return 'CC-' + '-'.join(elems) + (('-' + ver) if ver else '')


def clasifica(t):
    # E1: ambito por prosa castellana, antes que cualquier familia
    if AMBITO_ES.search(t):
        return 'MULTI', 'ambito por prosa castellana: se publican por separado bajo licencia'
    # E2: CC0 antes que el resto de CC
    if CC0.search(cabecera(t, 6)):
        return 'CC0-1.0', 'CC0'
    # E3: identificador CC COMPUESTO por elementos
    if CC_PRESENTE.search(cabecera(t, 24)) and not TITULO_NO_CC.search(cabecera(t, 12)):
        cid = cc_compuesto(t)
        if cid:
            return cid, 'compuesto por elementos: ' + cid
    # E4: MPL con la VERSION leida de la linea de version, no del nombre de familia
    m = MPL_VER.search(t)
    if m:
        return 'MPL-' + m.group(1), 'Mozilla Public License Version ' + m.group(1)
    return D.clasifica(t)
