#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Re-comprobacion de HUELLAS PUBLICADAS -- pasada 99 (travel). Nominacion 2 de la 98.

`98-D7` fue la PRIMERA vez que esta KB volvio a comprobar una huella sha256 que
ella misma habia publicado, y FALLO: `agents/top.md:1944-1945` publica los dos
ficheros de `riege` como 1.873 B / `a217930c3503` y hoy miden 1.871 B /
`d4a5559ce0ab`. Una huella existe PARA volver a comprobarse.

QUE ES UNA AFIRMACION DE HUELLA (definicion sellada, para que el denominador no
sea "un numero"): una fila o linea de los 8 ficheros de contenido que contenga
   (a) un slug `github.com/owner/repo`, y
   (b) la cadena `sha256` seguida de 12..64 hex en comillas invertidas.
El TAMANYO EN BYTES y la RUTA son OPCIONALES en la publicacion, asi que se
extraen cuando estan y se declaran ausentes cuando no.

🔴 NO SE DETECTA POR FORMA (`98-D6`, `89-D7` de retail, `97-D2`): no se coge
   "cualquier hex de 12" -- se exige el ROTULO `sha256` en la misma linea, y la
   lista de candidatos se IMPRIME para auditarse antes de publicar ninguna cifra.
"""
import re, sys, json, collections

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]

RE_SLUG  = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([\w.-]+)')
RE_SHA   = re.compile(r'sha256[^`]{0,30}`([0-9a-f]{12,64})`')
RE_SHA2  = re.compile(r'`([0-9a-f]{12,64})`[^`]{0,30}sha256')
RE_BYTES = re.compile(r'([0-9][0-9.,]*)\s*B\b')
# rutas publicadas como `main/LICENSE.md`, `master/LICENSE`, `LICENCE.txt`, `LICENSES/x.txt`
RE_RUTA  = re.compile(r'`((?:main/|master/)?(?:LICEN[CS]E|COPYING|NOTICE|LICENSES)[\w./-]*)`', re.I)

def limpia_slug(o, r):
    r = r.rstrip('.')
    if r.lower().endswith('.git'): r = r[:-4]
    return f"{o}/{r}"

def a_entero(s):
    s = s.replace('.', '').replace(',', '')
    return int(s) if s.isdigit() else None

def extrae():
    afirmaciones = []
    for f in FICHEROS:
        for i, linea in enumerate(open(f, encoding='utf-8'), 1):
            if 'sha256' not in linea.lower():
                continue
            hs = RE_SHA.findall(linea) + RE_SHA2.findall(linea)
            if not hs:
                continue
            slugs = [limpia_slug(*m) for m in RE_SLUG.findall(linea)]
            if not slugs:
                continue
            rutas = RE_RUTA.findall(linea)
            bs    = [a_entero(b) for b in RE_BYTES.findall(linea)]
            bs    = [b for b in bs if b and b > 40]
            afirmaciones.append({
                "fichero": f, "linea": i, "slugs": slugs, "huellas": hs,
                "rutas": rutas, "bytes": bs,
                "cardinalidad": (len(slugs), len(hs)),
                "texto": linea.strip()[:300],
            })
    return afirmaciones

if __name__ == "__main__":
    af = extrae()
    print(f"AFIRMACIONES DE HUELLA (rotulo `sha256` + slug en la MISMA linea): {len(af)}")
    hu = collections.Counter(h for a in af for h in a["huellas"])
    print(f"  huellas distintas: {len(hu)}   ocurrencias: {sum(hu.values())}")
    card = collections.Counter(a["cardinalidad"] for a in af)
    print("  cardinalidad (slugs, huellas) -> filas:")
    for k, v in sorted(card.items()):
        print(f"    {k}: {v}")
    simples = [a for a in af if a["cardinalidad"] == (1, 1)]
    print(f"  🔑 AFIRMACIONES SIMPLES (1 slug, 1 huella) = {len(simples)}")
    con_bytes = [a for a in simples if a["bytes"]]
    con_ruta  = [a for a in simples if a["rutas"]]
    print(f"     de ellas CON tamanyo en bytes: {len(con_bytes)}")
    print(f"     de ellas CON ruta publicada:   {len(con_ruta)}")
    if "--listar" in sys.argv:
        for a in simples:
            print(f"  - {a['fichero']}:{a['linea']} {a['slugs'][0]} "
                  f"{a['huellas'][0]} bytes={a['bytes'][:1]} ruta={a['rutas'][:1]}")
    if "--json" in sys.argv:
        json.dump(af, open("compose/pasada99_huellas_afirmadas.json", "w"), indent=1, ensure_ascii=False)
        print("  escrito compose/pasada99_huellas_afirmadas.json")
