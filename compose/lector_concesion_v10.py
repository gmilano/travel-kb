#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion v10 -- pasada 140, defecto `140-D2`. CERO RED.

EL CANAL QUE FALTABA: **NEGACION**.

`v9` anadio PARAFRASIS -- *«...under the terms of the <F>...»* concede. Lo que `v9` NO tiene
es una forma de ver que la MISMA frase puede ir NEGADA, y entonces dice exactamente lo
contrario. Medido en la 140 sobre un cuerpo real:

  `medusajs/medusa@develop/ENTERPRISE-LICENSE.md` dice:
    *«The Enterprise Edition materials ... are proprietary software. They are **not**
      licensed under the MIT License that applies to the remainder of this repository.»*

  `v9.parafrasis()` devuelve **`MIT`**, via `PARAFRASIS`, con la evidencia literal
  *«licensed under the MIT License»*. **La palabra `not` esta DOS PALABRAS a la izquierda y
  el lector no la ve.**

🔑 UN LECTOR DE CONCESION SIN CANAL DE NEGACION LEE UNA PROHIBICION COMO UNA CONCESION, Y EL
RESULTADO NO ES `OTRA` -- ES UNA FAMILIA PERMISIVA CON PINTA DE RESPUESTA. `OTRA` se audita;
`MIT` no. **El residuo era la salida SEGURA; la peligrosa es la que parece un dato.**

Es la familia de `89-D3` de retail (el «All rights reserved» del BSD leido como propietario:
el inverso exacto del error que la clase existe para cazar) y de `136-P2`. La diferencia es la
direccion: aqui el error es hacia lo PERMISIVO, que es la direccion cara para un estudio, y es
la cuarta vez que esta flota lo coge equivocandose en ese sentido.

Y el segundo hallazgo, que NO es un defecto y hay que distinguirlo: en
`MRJonam91/eu261-claim/COMMERCIAL-LICENSE.md` y `alexgoldhoorn/legal-eta/COMMERCIAL-LICENSE.md`
`v9` devuelve `AGPL-3.0` **y el repositorio SI es AGPL-3.0**. La frase es verdadera. Lo que
falla no es el dato: es que el FICHERO es la licencia COMERCIAL, y cita el copyleft para
ofrecer una SALIDA de el. ⇒ `familia_del_REPO` y `proposito_del_FICHERO` son dos preguntas, y
un lector que solo responde la primera no puede decir que hace el fichero.
"""
import os, re, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))

def _carga(nombre, alias):
    spec = importlib.util.spec_from_file_location(alias, os.path.join(AQUI, nombre))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

V9 = _carga("lector_concesion_v9.py", "V9")

# --------------------------------------------------------------- 1. NEGACION
# La ventana ANTES de la frase operativa en la que una negacion la invierte.
# 🔴 Se mide en PALABRAS, no en bytes: «are not licensed under» tiene la negacion a 1 palabra
# y «is not, and has never been, licensed under» a 6. Un limite en bytes recorta la segunda.
NEGADOR = re.compile(r'\b(not|never|no|neither|nor|without|except|excluding|cannot|may\s+not'
                     r'|shall\s+not|does\s+not|do\s+not|is\s+not|are\s+not|were\s+not'
                     r'|no\s+rights|nie|non|ni|sin|nao|n[aã]o)\b', re.I)
VENTANA_NEG = 12          # palabras

def negada(txt, pos):
    """True si la frase operativa que empieza en `pos` viene NEGADA."""
    previo = txt[:pos]
    palabras = re.findall(r"[\w'-]+", previo)[-VENTANA_NEG:]
    if not palabras:
        return False
    # Una negacion cuenta solo si no hay un PUNTO entre ella y la frase: «... is proprietary.
    # They are licensed under X» no esta negada por el «not» de la oracion anterior.
    trozo = " ".join(palabras)
    corte = previo.rfind(".")
    if corte != -1:
        ultima_oracion = previo[corte + 1:]
        trozo = " ".join(re.findall(r"[\w'-]+", ultima_oracion)[-VENTANA_NEG:])
    return bool(NEGADOR.search(trozo))

# --------------------------------------------------------------- 2. PROPOSITO DEL FICHERO
# Pregunta distinta de la familia: ¿que hace este fichero?
PROPOSITO = [
 ("RECORTE_EXCLUYE",  re.compile(r'\b(are|is)\s+not\s+licen[cs]ed\s+under'
                                 r'|\bproprietary\s+software\b'
                                 r'|\bcommercial\s+licen[cs]e\s+required\b', re.I)),
 ("OFERTA_DE_SALIDA", re.compile(r'\b(alternative|separate|commercial)\s+licen[cs]es?\b'
                                 r'[^.\n]{0,80}\b(available|arranged|offered)\b'
                                 r'|\bwithout\s+(the\s+)?(copyleft|AGPL|GPL)\b'
                                 r'|\bno\s+copyleft\s+obligations\b'
                                 r'|licenza\s+commerciale', re.I)),
 ("ENRUTADOR",        re.compile(r'^\s*\|[^|]*\|[^|]*\|', re.M)),
 ("TARIFA",           re.compile(r'(?:[€$£]\s?\d|\b(?:USD|EUR|GBP)\s?\d|\d+\s?(?:USD|EUR|GBP))'
                                 r'[^.\n]{0,40}(?:month|year|seat|user|tier)', re.I)),
]

def proposito(txt):
    return [n for n, p in PROPOSITO if p.search(txt)]

# --------------------------------------------------------------- 3. PARAFRASIS CON NEGACION
def parafrasis10(txt):
    """Como `v9.parafrasis`, pero una frase operativa NEGADA no concede: la descarta."""
    if V9.ARTICULADO.search(txt):
        return None, None, None
    for mo in V9.OPERATIVA.finditer(txt):
        ventana = txt[mo.end(): mo.end() + V9.VENTANA]
        if V9.NO_OPERATIVA.search(txt[max(0, mo.start() - 120): mo.start()]):
            continue
        for fam, pat in V9.REFERENCIA:
            mf = re.search(pat, ventana, re.I)
            if not mf:
                continue
            frase = txt[mo.start(): mo.end() + mf.end()].replace("\n", " ").strip()[:220]
            if negada(txt, mo.start()):
                # NO se devuelve como concesion. Se devuelve como EXCLUSION nombrada.
                return None, frase, fam
            return fam, frase, None
    return None, None, None

def analiza10(txt):
    r = dict(V9.analiza9(txt))
    fam, frase, excluida = parafrasis10(txt)
    r["PARAFRASIS_v10"] = fam
    r["familia_EXCLUIDA"] = excluida
    r["proposito"] = proposito(txt)
    if excluida and r.get("via_EFECTIVA") == "PARAFRASIS":
        # v9 habia concedido sobre una frase negada: se retira la concesion.
        r["familia_EFECTIVA"], r["via_EFECTIVA"] = "OTRA", "NEGADA"
        r["CONCEDE"] = False
    return r

# ================================================================== CONTROLES
def autotest():
    fallos, pruebas = [], 0
    def chk(nom, cond, det=""):
        nonlocal pruebas
        pruebas += 1
        if not cond: fallos.append(f"{nom}: {det}")

    # --- NEGATIVO, el cuerpo REAL que motivo v10
    neg = ("The Enterprise Edition materials identified below (the \"Enterprise Materials\") are "
           "proprietary software. They are not licensed under the MIT License that applies to "
           "the remainder of this repository.")
    f9, _ = V9.parafrasis(neg)
    f10, _, exc = parafrasis10(neg)
    chk("v9 SI se equivoca (si no, v10 no hace falta)", f9 == "MIT", f"v9 -> {f9}")
    chk("NEG v10 no concede sobre frase negada", f10 is None, f"v10 -> {f10}")
    chk("NEG v10 nombra la familia EXCLUIDA", exc == "MIT", f"excluida -> {exc}")

    # --- POSITIVO AL LADO (`89-D2`): una concesion de verdad SIGUE concediendo
    pos = ("This program is free software: you can redistribute it and/or modify it under the "
           "terms of the GNU Affero General Public License v3.")
    f, _, e = parafrasis10(pos)
    chk("POS concesion real sigue concediendo", f == "AGPL-3.0" and e is None, f"-> {f}/{e}")

    pos2 = "legaleta is published under the AGPL-3.0-or-later."
    f, _, e = parafrasis10(pos2)
    chk("POS 'published under' sigue concediendo", f == "AGPL-3.0", f"-> {f}")

    # --- NEGATIVO: una negacion de la ORACION ANTERIOR no debe invertir esta
    cruce = ("The data files are not included. This software is licensed under the MIT License.")
    f, _, e = parafrasis10(cruce)
    chk("NEG negacion de la oracion ANTERIOR no invierte", f == "MIT" and e is None, f"-> {f}/{e}")

    # --- NEGATIVO: fichero vacio
    chk("NEG vacio", parafrasis10("")[0] is None)

    # --- POSITIVO: el proposito se detecta en los cuerpos reales si estan
    D = os.path.join(AQUI, "pasada140_recortes")
    n = "medusajs_medusa__develop__ENTERPRISE-LICENSE.md"
    if os.path.exists(os.path.join(D, n)):
        t = open(os.path.join(D, n), encoding="utf-8").read()
        chk("POS proposito RECORTE_EXCLUYE en medusa", "RECORTE_EXCLUYE" in proposito(t),
            f"-> {proposito(t)}")
        chk("POS v10 retira la familia en medusa", analiza10(t)["familia_EFECTIVA"] == "OTRA",
            f'-> {analiza10(t)["familia_EFECTIVA"]}')
    return pruebas, fallos

if __name__ == "__main__":
    p, f = autotest()
    print(f"CONTROLES v10: {p - len(f)}/{p} pasan")
    for x in f: print("  FALLO:", x)
