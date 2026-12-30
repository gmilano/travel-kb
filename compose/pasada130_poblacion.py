#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`130-M4` -- LA POBLACION DE `130-P2`, CONTADA ANTES DE BARRERLA.

De los OCHO ficheros de contenido, las filas de tabla cuya celda de concesion
declara AUSENCIA: «sin fichero», «sin concesion localizable», `familia: None`,
`UNKNOWN`, «404 en las N grafias», «no hay fichero».

🔴 El sujeto de la fila es el PRIMER slug de la fila (`129-D3`: un `grep` de
subcadena no identifica al sujeto). Se descartan los que no son `owner/repo`:
rutas con extension, `github.com/...`, fracciones (`51/61`) y rutas de codigo.
CERO RED.
"""
import json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md",
            "intel/market.md", "intel/trends.md", "compose/patterns.md"]

AUSENCIA = re.compile(
    r'sin fichero|sin concesi[oó]n localizable|familia:\s*None|UNKNOWN|'
    r'404 en (las|los) \d+ graf|no hay fichero|ninguna concesi[oó]n|'
    r'sin concesi[oó]n de ning', re.I)

SLUG = re.compile(r'(?<![\w./-])([A-Za-z0-9][A-Za-z0-9_.-]{1,38})/([A-Za-z0-9][A-Za-z0-9_.-]{1,38})(?![\w/])')
EXT = re.compile(r'\.(md|py|json|sh|tsv|txt|toml|yml|yaml|js|ts|php|xml|csv)$', re.I)
RUIDO = {"github.com", "raw.githubusercontent.com", "search", "src", "master",
         "main", "blob", "tree", "LICENSES", "compose", "repos", "agents",
         "intel", "verticals", "api", "www.github.com", "refs", "heads"}


def slug_valido(o, n):
    if o in RUIDO or n in RUIDO:
        return False
    if EXT.search(n):
        return False
    if o.isdigit() and n.isdigit():          # fracciones «51/61»
        return False
    return True


if __name__ == "__main__":
    pobl, por_fichero = {}, {}
    for rel in FICHEROS:
        p = os.path.join(RAIZ, rel)
        if not os.path.exists(p):
            continue
        n = 0
        for linea in open(p, encoding="utf-8"):
            if not linea.lstrip().startswith("|"):
                continue
            if not AUSENCIA.search(linea):
                continue
            m = SLUG.search(linea)
            if not m:
                continue
            o, nm = m.group(1), m.group(2)
            if not slug_valido(o, nm):
                continue
            s = "%s/%s" % (o, nm)
            pobl.setdefault(s, []).append(rel)
            n += 1
        por_fichero[rel] = n
    out = {"POBLACION": sorted(pobl), "n_POBLACION": len(pobl),
           "filas_de_ausencia_por_fichero": por_fichero,
           "procedencia": {k: sorted(set(v)) for k, v in sorted(pobl.items())}}
    print(json.dumps(out, ensure_ascii=False, indent=1))
