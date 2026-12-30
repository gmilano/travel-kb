#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lector de concesion v2 -- pasada 122 (travel). REEMPLAZA a lector_concesion_mod.py.

Arregla CUATRO cegueras MEDIDAS en la pasada 122, cada una con su caso:

122-M2 / 111-D2  La lista de familias no tenia entrada para OSL, AFL, EPL ni PolyForm,
                 y esta KB publica 296 ocurrencias de esas cuatro. Ademas `familia()`
                 devuelve el PRIMER match sobre 8.000 caracteres, asi que una licencia
                 DERIVADA se lee como su pariente si el pariente esta antes en la lista
                 (EPL -> GPL-2.0, medido en hcengineering/platform; la MISMA ley que
                 `111-D2` ya habia medido con daydos/us-visa-appointment).
                 ARREGLO: se resuelve por LINEA DE TITULO antes que por cuerpo.

122-D4           Las 26 grafias son sensibles a MAYUSCULAS y no cubrian `.LESSER`.
                 Project-OSRM/osrm-backend publica `LICENSE.TXT` (HTTP 200) y el barrido
                 lo archivo como SIN FICHERO; GIScience/openrouteservice publica
                 `LICENSE.LESSER` (HTTP 200) y sin el la lectura da GPL-3.0 donde la
                 concesion es LGPL-3.0. 🔴 `agents/top.md:7913` YA habia registrado
                 `COPYING.LESSER` en 2026 y el modulo nunca lo recibio (Patron 224).

122-D6           Tomar el fichero MAS GRANDE invierte la convencion GNU: en un proyecto
                 LGPL el fichero grande es la GPL y el que concede es el PEQUENO
                 (`LICENSE.LESSER` / `COPYING.LESSER`). Se devuelven TODOS y se marca
                 cual MANDA.

122-D7           La regla de titulo es ciega a las licencias que NO SE NOMBRAN A SI
                 MISMAS: BSD, ISC y el MIT sin cabecera empiezan por el copyright.
                 maplibre/maplibre-gl-js lo demuestra: su fichero AGREGA concesiones de
                 terceros y el cuerpo devuelve MIT donde el titulo es BSD-3-Clause.
                 Por eso el cuerpo NO se elimina: se usa como respaldo y se DECLARA la via.
"""
import subprocess, sys, json, re

# 122-D4: variantes de CAJA y la familia `.LESSER`, que es la que CONCEDE en LGPL
NOMBRES = ["LICENSE","LICENSE.md","LICENSE.txt","LICENSE.TXT","LICENSE.rst","LICENCE",
           "LICENCE.md","LICENCE.txt","LICENCE.TXT","license","license.md","license.txt",
           "licence","licence.md","licence.txt","License","License.md","License.txt",
           "Licence","Licence.txt","COPYING","COPYING.txt","COPYING.TXT","COPYING.md",
           "COPYING.LESSER","LICENSE.LESSER","COPYRIGHT","NOTICE","LICENSE-MIT",
           "LICENSE-APACHE","MIT-LICENSE","MIT-LICENSE.txt","LICENSE.code","docs/LICENSE",
           "LICENSE.APACHE2","UNLICENSE"]
RAMAS_PREF = ["main","master"]          # 122-P6: si no hay ninguna, se usan las REALES
MANDA_SI_EXISTE = ("COPYING.LESSER","LICENSE.LESSER")   # 122-D6

TITULO = [
 ("EPL-2.0",  r'Eclipse Public License\s*-?\s*v?\s*2\.0'),
 ("EPL-1.0",  r'Eclipse Public License\s*-?\s*v?\s*1\.0'),
 ("EUPL-1.2", r'EUROPEAN UNION PUBLIC LICEN[CS]E\s*v?\.?\s*1\.2'),
 ("EUPL",     r'EUROPEAN UNION PUBLIC LICEN[CS]E'),
 ("OSL-3.0",  r'Open Software License\s*\(?\s*"?OSL"?\s*\)?\s*v?\.?\s*3\.0|Open Software License'),
 ("AFL-3.0",  r'Academic Free License'),
 ("PolyForm", r'PolyForm\s+\w+'),
 ("SSPL-1.0", r'Server Side Public License'),
 ("CDDL",     r'COMMON DEVELOPMENT AND DISTRIBUTION LICENSE'),
 ("Artistic-2.0", r'The Artistic License 2\.0'),
 ("Zlib",     r'zlib License'),
 ("MPL-2.0",  r'Mozilla Public License\s*,?\s*v(ersion)?\.?\s*2\.0'),
 ("LGPL-3.0", r'GNU LESSER GENERAL PUBLIC LICENSE.{0,40}Version 3'),
 ("LGPL-2.1", r'GNU LESSER GENERAL PUBLIC LICENSE.{0,40}Version 2\.1'),
 ("LGPL",     r'GNU LESSER GENERAL PUBLIC LICENSE|GNU LIBRARY GENERAL PUBLIC LICENSE'),
 ("AGPL-3.0", r'GNU AFFERO GENERAL PUBLIC LICENSE'),
 ("GPL-3.0",  r'GNU GENERAL PUBLIC LICENSE.{0,40}Version 3'),
 ("GPL-2.0",  r'GNU GENERAL PUBLIC LICENSE.{0,40}Version 2'),
 ("Apache-2.0", r'Apache License.{0,40}Version 2\.0'),
 ("MIT",      r'\bMIT License\b'),
 ("BSD-3",    r'BSD 3-Clause'), ("BSD-2", r'BSD 2-Clause'),
 ("ISC",      r'\bISC License\b'),
 ("CC-BY-SA-4.0", r'Attribution-ShareAlike 4\.0'),
 ("CC-BY-4.0",    r'Attribution 4\.0'),
 ("CC0",      r'CC0 1\.0'),
 ("ODbL",     r'Open Database License'),
 ("Unlicense", r'\bThe Unlicense\b'),
 ("BUSL",     r'Business Source License'),
 ("Elastic",  r'Elastic License'),
 ("Prosperity", r'Prosperity Public License'),
]

NO_CONCEDE = [r'All rights reserved\.?\s*$', r'Proprietary', r'COPYRIGHT HOLDER', r'YEAR:']

def linea_de_titulo(txt):
    ls = [l.strip() for l in txt.splitlines() if l.strip()]
    return " \u00b7 ".join(ls[:3])

def por_titulo(txt):
    t = linea_de_titulo(txt)
    for nom, pat in TITULO:
        if re.search(pat, t, re.I):
            return nom
    return None

def por_cuerpo(txt):
    """Respaldo. 122-D7: un fichero que AGREGA concesiones de terceros filtra la
    primera que casa, asi que el resultado se marca como via=CUERPO y NO es firme."""
    t = txt[:8000]
    for nom, pats in CUERPO:
        if all(re.search(p, t, re.I) for p in pats):
            return nom
    return None

CUERPO = [
 ("CC-BY-SA-4.0", [r'Attribution-ShareAlike 4\.0 International']),
 ("CC-BY-4.0",    [r'Attribution 4\.0 International']),
 ("CC0",          [r'CC0 1\.0 Universal']),
 ("ODbL",         [r'Open Database License']),
 ("Apache-2.0", [r'Apache License', r'Version 2\.0, January 2004']),
 ("MIT",        [r'Permission is hereby granted, free of charge']),
 ("ISC",        [r'Permission to use, copy, modify, and/or distribute this software']),
 ("BSD-3",      [r'Redistributions in binary form', r'name of the copyright holder']),
 ("BSD-2",      [r'Redistributions in binary form']),
 ("MPL-2.0",    [r'Mozilla Public License']),
 ("AGPL-3.0",   [r'GNU AFFERO GENERAL PUBLIC LICENSE']),
 ("LGPL",       [r'GNU LESSER GENERAL PUBLIC LICENSE']),   # 122-M2: ANTES que la GPL
 ("GPL-3.0",    [r'GNU GENERAL PUBLIC LICENSE', r'Version 3']),
 ("GPL-2.0",    [r'GNU GENERAL PUBLIC LICENSE', r'Version 2']),
 ("EUPL",       [r'EUROPEAN UNION PUBLIC LICENCE']),
 ("Unlicense",  [r'This is free and unencumbered software released into the public domain']),
 ("Prosperity", [r'Prosperity Public License']),
 ("BUSL",       [r'Business Source License']),
 ("Elastic",    [r'Elastic License']),
]

def familia(txt):
    """Devuelve (familia, via). via='TITULO' es FIRME; via='CUERPO' es indicativa."""
    f = por_titulo(txt)
    if f: return f, "TITULO"
    f = por_cuerpo(txt)
    return (f, "CUERPO") if f else (None, "NINGUNO")

def ramas_reales(slug):
    r = subprocess.run(["git","ls-remote","--heads","https://github.com/%s.git" % slug],
                       capture_output=True, text=True, timeout=40)
    if r.returncode != 0: return []
    h = sorted({l.split("refs/heads/")[1].strip()
                for l in r.stdout.splitlines() if "refs/heads/" in l})
    pref = [x for x in RAMAS_PREF if x in h]
    return pref if pref else h[:4]      # 122-P6: QloApps no tiene main NI master

def leer(slug):
    hallados = []
    for rama in ramas_reales(slug):
        for n in NOMBRES:
            url = "https://raw.githubusercontent.com/%s/%s/%s" % (slug, rama, n)
            r = subprocess.run(["curl","-s","-m","20","-w","\n%{http_code}",url],
                               capture_output=True, text=True)
            p = r.stdout.rsplit("\n",1)
            if len(p) != 2: continue
            cuerpo, code = p[0], p[1].strip()
            if code != "200" or len(cuerpo.strip()) < 20: continue   # 89-D8
            fam, via = familia(cuerpo)
            hallados.append({"ruta": "%s/%s" % (rama, n), "bytes": len(cuerpo.encode()),
                             "familia": fam, "via": via,
                             "MANDA": n in MANDA_SI_EXISTE,
                             "linea_de_titulo": linea_de_titulo(cuerpo)[:160]})
        if hallados: break
    return hallados

def concesion(slug):
    h = leer(slug)
    if not h:
        return {"ficheros": [], "n_ficheros": 0,
                "sin_concesion_en_%d_grafias" % len(NOMBRES): True}
    manda = [x for x in h if x["MANDA"]]          # 122-D6: el .LESSER manda
    firme = [x for x in h if x["via"] == "TITULO"]
    elegido = (manda or firme or h)[0]
    return {"ficheros": h, "n_ficheros": len(h),
            "familia_que_MANDA": elegido["familia"], "via": elegido["via"],
            "ruta_que_MANDA": elegido["ruta"],
            "familias_halladas": sorted({x["familia"] for x in h if x["familia"]}),
            "OJO_agrega_terceros": len(h) == 1 and elegido["via"] == "CUERPO"}

if __name__ == "__main__":
    print(json.dumps({s: concesion(s) for s in sys.argv[1:]}, ensure_ascii=False, indent=1))
