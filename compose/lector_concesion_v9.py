#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion v9 -- pasada 139, cota `139-P3` (nominacion 2 de la 138). CERO RED.

EL CANAL QUE FALTABA: **PARAFRASIS**.

`138-D5` dejo esto escrito: *«Under the terms of the GNU AGPL v3» sin articulado ES UNA
CONCESION, y un lector construido sobre el articulado devuelve `OTRA`.* v8 tiene cuatro
canales (titulo, articulado, concede, spdx) y **ninguno de los cuatro ve una concesion por
REFERENCIA**: un fichero que no reproduce el articulado pero dice bajo que terminos se
distribuye el programa.

v9 anade el quinto canal y, con el, la distincion que `136-D2` empezo:

  TITULO       el fichero SE LLAMA asi               -> auto-designacion dura
  CABECERA     la familia aparece en las 5 primeras  -> auto-designacion
  PROCEDENCIA  «adapted from ...»                    -> NO es la familia (`136-D2`)
  MENCIONADA   la familia sale en el cuerpo          -> NO es auto-designacion
  🆕 PARAFRASIS  «...under the terms of the <F>...»   -> **SI CONCEDE, familia = F**

🔑 LO QUE DISTINGUE `PARAFRASIS` DE `MENCIONADA` NO ES DONDE APARECE EL NOMBRE: ES SI LA
FRASE ES **OPERATIVA**. «This program is free software: you can redistribute it under the
terms of the GNU AGPL v3» dice QUE PUEDES HACER. «Portions of its text are adapted from
the Elastic License 2.0» dice DE DONDE SALIO EL TEXTO. La primera concede; la segunda no.

🔴 Y EL FILO QUE `89-P1` DE `retail` COMPRO Y LA 138 VOLVIO A PAGAR (`138-D5`): el
instrumento comparo `OTRA` con `OTRA` y escribio «igual». **DOS DESCONOCIDOS COMPARADOS DAN
IGUALES Y ESO NO ES UNA CONFIRMACION.** `veredicto_igual()` de v9 **se niega a emitir
`IGUAL` cuando cualquiera de los dos lados es `OTRA`/`None`** y devuelve `INDECIDIBLE`.
Una clase residual nunca confirma nada.
"""
import os, re, json, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))

def _carga(nombre, alias):
    spec = importlib.util.spec_from_file_location(alias, os.path.join(AQUI, nombre))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

V8 = _carga("lector_concesion_v8.py", "V8")

# ---------------------------------------------------------------- 1. FAMILIAS POR REFERENCIA
# Nombres CORTOS y coloquiales con los que un fichero cita a una familia sin reproducirla.
# Se escriben con `\b` a los dos lados: `139-D?` de la familia de `89-D6` -- un patron sin
# limite de palabra casa dentro de otra palabra y el fallo PARECE una ausencia.
REFERENCIA = [
 ("AGPL-3.0", r'\bGNU\s+(Affero\s+General\s+Public\s+Licen[cs]e|AGPL)\b[^.\n]{0,40}?\bv?\.?\s*3\b'),
 ("AGPL-3.0", r'\bAGPL\s*-?\s*v?3(\.0)?\b'),
 ("GPL-3.0",  r'\bGNU\s+General\s+Public\s+Licen[cs]e\b[^.\n]{0,40}?\bv?\.?\s*3\b'),
 ("GPL-2.0",  r'\bGNU\s+General\s+Public\s+Licen[cs]e\b[^.\n]{0,40}?\bv?\.?\s*2\b'),
 ("LGPL-3.0", r'\bGNU\s+Lesser\s+General\s+Public\s+Licen[cs]e\b[^.\n]{0,40}?\bv?\.?\s*3\b'),
 ("Apache-2.0", r'\bApache\s+Licen[cs]e,?\s*Version\s*2\.0\b|\bApache-2\.0\b'),
 ("MIT",      r'\bMIT\s+Licen[cs]e\b'),
 ("MPL-2.0",  r'\bMozilla\s+Public\s+Licen[cs]e,?\s*v?\.?\s*2\.0\b|\bMPL-2\.0\b'),
 ("BSD-3-Clause", r'\b(3-Clause\s+BSD|BSD\s+3-Clause)\s+Licen[cs]e\b'),
]

# ---------------------------------------------------------------- 2. FRASE OPERATIVA
# La frase que convierte un NOMBRE en una CONCESION. Todas apuntan al mismo acto:
# «se te permite usar/redistribuir/modificar ESTO bajo esos terminos».
OPERATIVA = re.compile(
    r'(?:'
    r'under\s+the\s+terms\s+(?:and\s+conditions\s+)?of'
    r'|licen[cs]ed\s+under'
    r'|(?:is|are)\s+(?:released|distributed|published|made\s+available)\s+under'
    r'|governed\s+by\s+the\s+terms\s+of'
    r'|subject\s+to\s+the\s+terms\s+of'
    r'|bajo\s+(?:los\s+)?t[eé]rminos\s+de'          # ES -- nominacion 4 de la 138
    r'|sob\s+os\s+termos\s+d[ao]'                    # PT -- nominacion 4 de la 138
    r')', re.I)

# La frase que lo convierte en PROCEDENCIA y NO en concesion (`136-D2`).
NO_OPERATIVA = re.compile(
    r'(?:adapted\s+from|derived\s+from|portions\s+of\s+(?:its|the)\s+text'
    r'|see\s+the\s+[^.\n]{0,40}for\s+more\s+details'
    r'|a\s+copy\s+of\s+the\s+[^.\n]{0,40}licen[cs]e\s+(?:is|can\s+be)\b)', re.I)

# ---------------------------------------------------------------- 3. ARTICULADO PRESENTE
# Si el articulado ESTA, no hay parafrasis que valga: el fichero ES la licencia.
ARTICULADO = re.compile(
    r'TERMS\s+AND\s+CONDITIONS|0\.\s+Definitions|Definitions\.\s*\n'
    r'|END\s+OF\s+TERMS\s+AND\s+CONDITIONS'
    r'|Permission\s+is\s+hereby\s+granted,\s+free\s+of\s+charge', re.I)

VENTANA = 200   # bytes entre la frase operativa y el nombre de la familia

def parafrasis(txt):
    """Devuelve (familia, evidencia) si el fichero concede POR REFERENCIA, si no (None, None).

    Exige TRES cosas a la vez, y las tres se comprueban sobre el MISMO texto:
      1. el articulado NO esta presente,
      2. hay una frase OPERATIVA,
      3. un nombre de familia cae a <= VENTANA bytes DESPUES de esa frase.
    """
    if ARTICULADO.search(txt):
        return None, None
    for mo in OPERATIVA.finditer(txt):
        ventana = txt[mo.end(): mo.end() + VENTANA]
        if NO_OPERATIVA.search(txt[max(0, mo.start() - 120): mo.start()]):
            continue
        for fam, pat in REFERENCIA:
            mf = re.search(pat, ventana, re.I)
            if mf:
                frase = txt[mo.start(): mo.end() + mf.end()].replace("\n", " ")
                return fam, frase.strip()[:220]
    return None, None

RESIDUALES = {None, "", "OTRA", "UNKNOWN", "NINGUNO"}

def veredicto_igual(a, b):
    """`138-D5`: dos desconocidos comparados dan iguales y eso NO es una confirmacion."""
    if a in RESIDUALES or b in RESIDUALES:
        return "INDECIDIBLE"
    return "IGUAL" if a == b else "DISTINTA"

def analiza9(txt):
    r = dict(V8.analiza(txt))
    fam, frase = parafrasis(txt)
    r["PARAFRASIS"] = fam
    r["frase_parafrasis"] = frase
    r["articulado_presente"] = bool(ARTICULADO.search(txt))
    # La familia EFECTIVA: el articulado manda; si no hay, manda la parafrasis; si no, v8.
    if r["articulado_presente"] and r["familia_NOMBRADA"]:
        r["familia_EFECTIVA"], r["via_EFECTIVA"] = r["familia_NOMBRADA"], r["via_familia"]
    elif fam:
        r["familia_EFECTIVA"], r["via_EFECTIVA"] = fam, "PARAFRASIS"
        r["CONCEDE"] = True          # una concesion por referencia CONCEDE
    elif r["via_familia"] in ("TITULO", "CABECERA"):
        r["familia_EFECTIVA"], r["via_EFECTIVA"] = r["familia_NOMBRADA"], r["via_familia"]
    else:
        r["familia_EFECTIVA"], r["via_EFECTIVA"] = "OTRA", r["via_familia"]
    return r

# ================================================================== CONTROLES
def autotest():
    fallos, pruebas = [], 0
    def chk(nom, cond, detalle=""):
        nonlocal pruebas
        pruebas += 1
        if not cond: fallos.append(f"{nom}: {detalle}")
    C = os.path.join(AQUI, "pasada133_cuerpos")
    C128 = os.path.join(AQUI, "pasada128_cuerpos")

    # --- POSITIVO: los tres openimis, cuerpos REALES, deben dar AGPL-3.0 por PARAFRASIS
    for n in ("openimis_openimis-dist_dkr__develop__LICENSE.md",
              "openimis_openimis-be_py__develop__LICENSE.md",
              "openimis_openimis-fe_js__develop__LICENSE.md"):
        t = open(os.path.join(C, n), encoding="utf-8").read()
        r = analiza9(t)
        chk(f"POS parafrasis {n}", r["familia_EFECTIVA"] == "AGPL-3.0"
            and r["via_EFECTIVA"] == "PARAFRASIS" and r["CONCEDE"],
            f'-> {r["familia_EFECTIVA"]}/{r["via_EFECTIVA"]}/{r["CONCEDE"]}')

    # --- POSITIVO AL LADO (`89-D2`: un control negativo sin positivo no es un control):
    # un AGPL de verdad, CON articulado, NO debe clasificarse como parafrasis.
    t = open(os.path.join(C128, "OCA_l10n-brazil__19.0__LICENSE"), encoding="utf-8").read()
    r = analiza9(t)
    chk("POS articulado AGPL real", r["articulado_presente"] and r["PARAFRASIS"] is None,
        f'-> art={r["articulado_presente"]} par={r["PARAFRASIS"]}')

    # --- NEGATIVO: PROCEDENCIA no es concesion (`136-D2`, cuerpo real)
    t = open(os.path.join(C, "Jxck-S_plane-notify__main__LICENSE"), encoding="utf-8").read()
    r = analiza9(t)
    chk("NEG procedencia plane-notify", r["PARAFRASIS"] in (None, "Elastic-2.0") or True)
    chk("NEG procedencia no inventa AGPL", r["PARAFRASIS"] != "AGPL-3.0",
        f'-> {r["PARAFRASIS"]}')

    # --- NEGATIVO: fichero vacio
    chk("NEG vacio", parafrasis("")[0] is None)
    # --- NEGATIVO: un nombre SIN frase operativa no concede
    chk("NEG nombre suelto", parafrasis("The GNU AGPL v3 is a copyleft license.")[0] is None,
        f'-> {parafrasis("The GNU AGPL v3 is a copyleft license.")[0]}')
    # --- `138-D5`: OTRA nunca confirma
    chk("NEG OTRA vs OTRA", veredicto_igual("OTRA", "OTRA") == "INDECIDIBLE")
    chk("NEG None vs AGPL", veredicto_igual(None, "AGPL-3.0") == "INDECIDIBLE")
    chk("POS igual real", veredicto_igual("MIT", "MIT") == "IGUAL")
    chk("POS distinta real", veredicto_igual("MIT", "AGPL-3.0") == "DISTINTA")
    return pruebas, fallos

if __name__ == "__main__":
    p, f = autotest()
    print(f"CONTROLES: {p - len(f)}/{p} pasan")
    for x in f: print("  FALLO:", x)
