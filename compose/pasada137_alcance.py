#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-P2`: EL ALCANCE, BARRIDO A PROPOSITO sobre los 405 cuerpos.

La 136 encontro el alcance partido de TRES formas sin buscarlo (por ruta en `n8n`, por tipo
REUSE en `transmodel-api`, por directorio en `headway`). Ninguna cota preguntaba por el.
Aqui se barre a proposito. PREDICCION SELLADA ANTES DE CONTAR: **14 repositorios**
con mas de una licencia segun la parte; ACIERTO si el medido cae en [8, 25].

CERO RED.
"""
import os, sys, json, importlib.util, collections, re
AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
M1 = _carga("pasada137_mencion.py", "M1")

# Marcas de ALCANCE. Cada una con su nombre, para poder decir CUAL disparo.
MARCAS = [
 ("ruta_ee",        re.compile(r'\.ee\.|["/\s]\.ee\b|\bee/', re.I)),
 ("directorio",     re.compile(r'\b(files? in (the )?|contents? of (the )?|code in (the )?)'
                               r'[`"\']?[\w./-]+/[`"\']?\s+(directory|folder|are|is)', re.I)),
 ("reuse_spdx",     re.compile(r'SPDX-FileCopyrightText|SPDX-License-Identifier', re.I)),
 ("portions",       re.compile(r'portions? of (this|the|its) (software|work|text|code)', re.I)),
 ("excepto",        re.compile(r'with the exception of|except as (expressly )?'
                               r'(granted|provided|set forth|otherwise)|except for the', re.I)),
 ("excluding",      re.compile(r'\bexcluding\b|\bnot licensed\b|\bis not covered by\b', re.I)),
 ("solo_codigo",    re.compile(r'\(code only\)|code only\b|source code only', re.I)),
 ("dual",           re.compile(r'dual[- ]licen[cs]ed|licen[cs]ed under (either|both)', re.I)),
]
# Marcas que por si solas NO son alcance partido: boilerplate de casi toda licencia.
RUIDO = {"reuse_spdx"}

def main():
    idx = M1.indice(); conocidos = M1.repos_con_rama(idx)

    # ----------------------------------------- CONTROLES, antes de contar nada
    print("=== CONTROLES de las marcas de alcance (fixtures, no corpus) ===")
    ctrl = [
      ("portions",  "Portions of this software are licensed under the MIT License.", True),
      ("portions",  "This software is licensed under the MIT License.",              False),
      ("excepto",   "All rights reserved except as granted below.",                  True),
      ("excepto",   "All rights reserved.",                                          False),
      ("solo_codigo","MIT License (code only)",                                      True),
      ("solo_codigo","MIT License",                                                  False),
      ("excluding", "The whole repository is licensed, excluding the sample data.",  True),
      ("excluding", "The whole repository is licensed under Apache 2.0.",            False),
      ("dual",      "This crate is dual-licensed under MIT or Apache-2.0.",          True),
      ("dual",      "This crate is licensed under MIT.",                             False),
      ("ruta_ee",   'files ending in ".ee.ts" are not covered',                      True),
      ("ruta_ee",   'files ending in ".ts" are covered',                             False),
    ]
    pat = dict(MARCAS); mal = 0
    for nom, txt, esp in ctrl:
        got = bool(pat[nom].search(txt)); ok = got == esp
        if not ok: mal += 1
        print("  %-11s %-5s esperado %-5s %s" % (nom, got, esp, "OK" if ok else "🔴 FALLA"))
    pos = sum(1 for _, _, e in ctrl if e)
    print("  %d controles: %d POSITIVOS + %d negativos -> %s" %
          (len(ctrl), pos, len(ctrl) - pos, "TODOS PASAN" if not mal else "🔴 %d FALLAN" % mal))
    if mal: return 1
    print()

    # ----------------------------------------- el barrido
    por_repo = collections.defaultdict(set)
    detalle = collections.defaultdict(lambda: collections.defaultdict(list))
    for nom, ruta in sorted(idx.items()):
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        repo, fich = M1.clave_repo(nom, conocidos)
        for mn, mp in MARCAS:
            m = mp.search(txt)
            if m:
                por_repo[repo].add(mn)
                detalle[repo][mn].append((fich, m.group(0)[:60].replace("\n", " ")))

    disparos = collections.Counter(m for ms in por_repo.values() for m in ms)
    print("=== DISPAROS POR MARCA (sobre %d repos) ===" % len(conocidos))
    for mn, _ in MARCAS:
        print("  %-11s %4d repos %s" % (mn, disparos[mn], "(RUIDO, no cuenta solo)" if mn in RUIDO else ""))
    print()

    # alcance partido = al menos UNA marca que no sea ruido
    partidos = {r: sorted(ms - RUIDO) for r, ms in por_repo.items() if ms - RUIDO}
    print("=== `137-P2` — REPOSITORIOS CON MAS DE UNA LICENCIA SEGUN LA PARTE ===")
    print("    PREDICCION SELLADA: 14   ·   MEDIDO: %d   ·   bar [8, 25] -> %s" %
          (len(partidos), "ACIERTO" if 8 <= len(partidos) <= 25 else "REFUTADA"))
    print()
    print("  %-44s %s" % ("repositorio", "marcas"))
    for r in sorted(partidos):
        print("  %-44s %s" % (r[:44], ",".join(partidos[r])))
    print()
    print("=== EVIDENCIA LITERAL, repo por repo ===")
    for r in sorted(partidos):
        print("  🔹 %s" % r)
        for mn in partidos[r]:
            f, frag = detalle[r][mn][0]
            print("      %-11s %-28s «%s»" % (mn, (f or "")[:28], frag))
    json.dump({"prediccion": 14, "medido": len(partidos),
               "disparos": dict(disparos), "ruido": sorted(RUIDO),
               "partidos": partidos,
               "evidencia": {r: {m: detalle[r][m] for m in partidos[r]} for r in partidos}},
              open(os.path.join(AQUI, "pasada137_alcance.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
