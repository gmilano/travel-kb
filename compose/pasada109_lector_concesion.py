#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion de la pasada 109 (travel). LEE EL FICHERO, no el badge.
🔴 `89-D9`/`108-D9`: barrido ANCHO de nombres -- `LICENCE` britanica y `COPYING` incluidos.
🔴 `108-D4`: rama `EUPL` presente; y una rama por CADA familia que esta KB ya nombra.
🔴 `108-D6`: `curl https://github.com/<slug>` es 403 UNIVERSAL. Canal: raw.githubusercontent.com.
🔴 `curl -sI` es 403 (18.a pasada): se usa `-s -o /dev/null -w '%{http_code}'`.
🔴 `166`: el campo `license` de la API es UNA asercion de tercero; aqui NO decide.
"""
import subprocess, json, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)

NOMBRES = ["LICENSE","LICENCE","LICENSE.md","LICENCE.md","LICENSE.txt","LICENCE.txt",
           "COPYING","COPYING.txt","COPYING.md","LICENSE-MIT","LICENSE.MIT","license",
           "licence","license.md","license.txt","LICENSE-APACHE","NOTICE","UNLICENSE",
           "LICENSE.rst","COPYRIGHT"]
RAMAS = ["main","master"]

def raw(slug, rama, nombre):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"
    p = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}",url],
                       capture_output=True, text=True, timeout=60)
    if p.stdout.strip() != "200": return None, p.stdout.strip()
    q = subprocess.run(["curl","-s",url], capture_output=True, text=True, timeout=60)
    return q.stdout, "200"

FAM = [
 ("AGPL-3.0",     [r'GNU AFFERO GENERAL PUBLIC LICENSE']),
 ("LGPL-3.0",     [r'GNU LESSER GENERAL PUBLIC LICENSE']),
 ("GPL-3.0",      [r'GNU GENERAL PUBLIC LICENSE[\s\S]{0,400}Version 3']),
 ("GPL-2.0",      [r'GNU GENERAL PUBLIC LICENSE[\s\S]{0,400}Version 2']),
 ("EUPL-1.2",     [r'EUROPEAN UNION PUBLIC LICENCE v?\.?\s*1\.2', r'EUPL[\s\-]?1\.2']),
 ("EUPL-1.1",     [r'EUROPEAN UNION PUBLIC LICENCE v?\.?\s*1\.1']),
 ("Apache-2.0",   [r'Apache License[\s\S]{0,200}Version 2\.0']),
 ("MPL-2.0",      [r'Mozilla Public License Version 2\.0']),
 ("EPL-2.0",      [r'Eclipse Public License - v ?2\.0', r'Eclipse Public License,? Version 2\.0']),
 # 🔴 `109-D4`: el cuerpo de EPL-1.0 NO empieza por su titulo, empieza por
 # "THE ACCOMPANYING PROGRAM IS PROVIDED UNDER THE TERMS OF THIS ECLIPSE PUBLIC LICENSE".
 # Es EXACTAMENTE `108-D4` (rama EUPL ausente) con otra familia: el lector sin la rama
 # publica None, y None se lee como "sin concesion".
 ("EPL-1.0",      [r'Eclipse Public License - v ?1\.0', r'Eclipse Public License,? Version 1\.0',
                   r'ACCOMPANYING PROGRAM IS PROVIDED UNDER THE TERMS OF THIS ECLIPSE PUBLIC']),
 ("BSD-3-Clause", [r'Redistributions of source code[\s\S]{0,1200}name of the copyright holder']),
 ("BSD-2-Clause", [r'Redistributions of source code[\s\S]{0,900}DISCLAIMED']),
 ("ISC",          [r'ISC License', r'Permission to use, copy, modify, and/?o?r? distribute']),
 ("MIT",          [r'MIT License', r'Permission is hereby granted, free of charge']),
 ("Unlicense",    [r'This is free and unencumbered software released into the public domain']),
 ("CC0-1.0",      [r'CC0 1\.0', r'Creative Commons Zero']),
 ("CC-BY-4.0",    [r'Attribution 4\.0 International']),
 ("CC-BY-SA-4.0", [r'Attribution-ShareAlike 4\.0']),
 ("CC-BY-NC",     [r'Attribution-NonCommercial']),
 ("ODbL",         [r'Open Database License', r'ODbL']),
]
def familia(t):
    if not t: return None, []
    cab = t[:4000]
    hits = [f for f, pats in FAM if any(re.search(p, cab, re.I) for p in pats)]
    return (hits[0] if hits else None), hits

CANDIDATOS = json.loads(sys.argv[1]) if len(sys.argv) > 1 else []
print(f"=== LECTURA DE CONCESION de {len(CANDIDATOS)} candidatos\n")
out = []
for slug in CANDIDATOS:
    # 🔴 `109-D3`: parar en el PRIMER fichero hallado hace INVISIBLE un reparto DOBLE.
    # Un proyecto Rust tipico envia LICENSE-MIT **y** LICENSE-APACHE: quien corta al primero
    # publica una mitad del permiso como si fuera el permiso. Se barren TODOS los nombres.
    ficheros = []
    for rama in RAMAS:
        for nombre in NOMBRES:
            t, cod = raw(slug, rama, nombre)
            if t is None: continue
            fam, todas = familia(t)
            ficheros.append({"rama": rama, "fichero": nombre, "bytes": len(t.encode()),
                             "familia_LEIDA": fam, "familias_vistas": todas,
                             "primera_linea": t.strip().split("\n")[0][:110]})
        if ficheros: break        # una rama basta; no se mezclan ramas
    hallado = None
    if ficheros:
        fams = sorted({f["familia_LEIDA"] for f in ficheros if f["familia_LEIDA"]})
        pr = ficheros[0]
        hallado = {"slug": slug, "rama": pr["rama"], "fichero": pr["fichero"],
                   "bytes": pr["bytes"], "familia_LEIDA": pr["familia_LEIDA"],
                   "familias_vistas": pr["familias_vistas"],
                   "primera_linea": pr["primera_linea"],
                   "n_ficheros": len(ficheros), "TODAS_LAS_FAMILIAS": fams,
                   "REPARTO_DOBLE": len(fams) > 1,
                   "ficheros": [{k: v for k, v in f.items() if k != "primera_linea"}
                                for f in ficheros]}
    if not hallado:
        hallado = {"slug": slug, "familia_LEIDA": None, "fichero": None,
                   "nota": f"sin fichero de concesion en {len(NOMBRES)} nombres x {len(RAMAS)} ramas"}
        print(f"  🔴 {slug:<48} SIN CONCESION ({len(NOMBRES)}x{len(RAMAS)} sondas)")
    else:
        print(f"  {'✅' if hallado['familia_LEIDA'] else '⚠️ '} {slug:<48} "
              f"{str(hallado['familia_LEIDA']):<14} {hallado['fichero']}@{hallado['rama']} "
              f"{hallado['bytes']} B")
        if hallado.get("REPARTO_DOBLE"):
            print(f"      🥇 REPARTO DOBLE: {hallado['TODAS_LAS_FAMILIAS']} en "
                  f"{hallado['n_ficheros']} ficheros -> "
                  f"{[f['fichero'] for f in hallado['ficheros']]} (`Patron 166`)")
        if len(hallado["familias_vistas"]) > 1:
            print(f"      ⚠️ MAS DE UNA familia en el texto: {hallado['familias_vistas']} (`Patron 166`)")
        print(f"      :: {hallado['primera_linea']}")
    out.append(hallado)
json.dump(out, open("compose/pasada109_concesiones.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\n  escrito compose/pasada109_concesiones.json")
