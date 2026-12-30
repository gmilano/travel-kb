#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""123-M3 (travel). Dimensiona el hallazgo de 123-P1/P2 sobre las 61 subcarpetas.

Pregunta: en los modulos que QloApps escribe (no los heredados de PrestaShop),
la CABECERA del .php dice OSL-3.0 y apunta a LICENSE.md "where the license is bundled".
Que hay REALMENTE en ese LICENSE.md?
"""
import json, re, subprocess

REPO = "/tmp/qlo-tree"
def g(*a):
    r = subprocess.run(["git","-C",REPO]+list(a), capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""

dirs = []
for l in g("ls-tree","HEAD","modules/").strip().split("\n"):
    if not l.strip(): continue
    meta, nombre = l.split("\t",1)
    if meta.split()[1] == "tree": dirs.append(nombre.replace("modules/",""))
dirs.sort()

EULA = re.compile(r'SOFTWARE LICENCE AGREEMENT', re.I)
OSLT = re.compile(r'Open Software Licen[cs]e', re.I)
AFLT = re.compile(r'Academic Free Licen[cs]e', re.I)

cls = {"EULA_COMERCIAL_WEBKUL":[], "OSL_REAL":[], "AFL_REAL":[], "OTRO_FICHERO":[], "SIN_FICHERO":[]}
hdr = {"cabecera_OSL":[], "cabecera_AFL":[], "cabecera_NINGUNA":[]}
contradice = []

for m in dirs:
    nombres = []
    for l in g("ls-tree","HEAD","modules/%s/"%m).strip().split("\n"):
        if l.strip(): nombres.append(l.split("\t",1)[1].split("/")[-1])
    lic = [n for n in nombres if re.match(r'^(LICEN[CS]E|COPYING|licen[cs]e)', n)]
    cuerpo = g("show","HEAD:modules/%s/%s"%(m,lic[0])) if lic else ""
    if not lic: cls["SIN_FICHERO"].append(m)
    elif EULA.search(cuerpo[:300]): cls["EULA_COMERCIAL_WEBKUL"].append(m)
    elif OSLT.search(cuerpo[:300]): cls["OSL_REAL"].append(m)
    elif AFLT.search(cuerpo[:300]): cls["AFL_REAL"].append(m)
    else: cls["OTRO_FICHERO"].append(m)

    phps = [n for n in nombres if n.lower().endswith(".php")]
    cab = ""
    for cand in ([m+".php"] if (m+".php") in phps else []) + phps[:2]:
        c = g("show","HEAD:modules/%s/%s"%(m,cand))
        if c: cab = c[:3000]; break
    if OSLT.search(cab): hdr["cabecera_OSL"].append(m)
    elif AFLT.search(cab): hdr["cabecera_AFL"].append(m)
    else: hdr["cabecera_NINGUNA"].append(m)

    # la contradiccion: cabecera dice OSL, el fichero que la cabecera CITA es un EULA comercial
    if OSLT.search(cab) and lic and EULA.search(cuerpo[:300]):
        contradice.append({"modulo": m, "fichero": lic[0], "bytes": len(cuerpo)})

ej = g("show","HEAD:modules/hotelreservationsystem/LICENSE.md")
clausulas = [l.strip()[:230] for l in ej.split("\n") if re.search(
    r'Derivative Works by the Licensee is prohibited|date of the purchase|migrate the domain license|'
    r'sell, distribute, sub-license|License Fees shall be non-refundable', l)]

sal = {"instrumento":"123-M3 (dimension del EULA en los modulos de QloApps)",
 "canal":"clon --filter=tree:0 de Qloapps/QloApps@develop",
 "subcarpetas": len(dirs),
 "reparto_FICHERO": {k: len(v) for k,v in cls.items()},
 "reparto_CABECERA": {k: len(v) for k,v in hdr.items()},
 "n_CONTRADICEN_cabecera_OSL_vs_fichero_EULA": len(contradice),
 "CONTRADICEN": contradice,
 "clausulas_operativas_del_EULA": clausulas,
 "EULA_menciona_OSL": len(OSLT.findall(ej)),
 "EULA_menciona_AFL": len(AFLT.findall(ej)),
 "detalle": cls}
print(json.dumps(sal, ensure_ascii=False, indent=1))
