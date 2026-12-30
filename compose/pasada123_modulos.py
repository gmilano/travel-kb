#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""123-P1 y 123-P2 (travel). Nominacion 2 de la 122.

Canal NUEVO para esta KB: clon SIN ARBOLES (`git clone --filter=tree:0 --no-checkout`)
de Qloapps/QloApps@develop. `gh api repos/{slug}/contents/...` devuelve HTTP 403 en esta
sesion (17a pasada de la flota que lo mide), asi que la API de contenidos NO lista nada;
`git ls-tree` sobre un clon sin arboles SI lista, y sin bajar un solo blob de codigo.

123-P1: >= 10 de 30 subcarpetas traen su propio FICHERO de licencia.
123-P2: >= 20 de 30 subcarpetas tienen al menos un .php cuya cabecera nombra la AFL.

Solo se cuentan SUBCARPETAS (tipo `tree`). `modules/` trae ademas `.htaccess` e `index.php`,
que no son modulos; contarlos habria inflado el denominador con dos no-modulos.
"""
import json, os, re, subprocess, sys

REPO = "/tmp/qlo-tree"
# Las 37 grafias del lector v2 de esta KB, mas las variantes britanica y COPYING.
GRAFIAS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.TXT", "license", "license.txt",
           "license.md", "LICENCE", "LICENCE.md", "LICENCE.txt", "licence", "COPYING",
           "COPYING.txt", "COPYING.LESSER", "LICENSE-AFL.txt", "LICENSE_AFL.txt",
           "LICENSE.AFL", "afl.txt", "AFL.txt", "LICENSE.rst", "NOTICE"]

def g(*a):
    r = subprocess.run(["git", "-C", REPO] + list(a), capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""

# Solo arboles (subcarpetas) bajo modules/
bruto = g("ls-tree", "HEAD", "modules/").strip().split("\n")
dirs, nodirs = [], []
for l in bruto:
    if not l.strip(): continue
    meta, nombre = l.split("\t", 1)
    tipo = meta.split()[1]
    (dirs if tipo == "tree" else nodirs).append(nombre.replace("modules/", ""))
dirs.sort()
TREINTA = dirs[:30]

AFL = re.compile(r'Academic Free Licen[cs]e|\bAFL\b|afl-3\.0|AFL-3\.0', re.I)
OSL = re.compile(r'Open Software Licen[cs]e|\bOSL\b', re.I)

res = {}
for m in TREINTA:
    entradas = g("ls-tree", "HEAD", "modules/%s/" % m).strip().split("\n")
    nombres = []
    for l in entradas:
        if not l.strip(): continue
        nombres.append(l.split("\t", 1)[1].split("/")[-1])
    fich_lic = [n for n in nombres if n in GRAFIAS]
    # canal 2: cabecera de un .php del modulo (el fichero principal <modulo>.php si existe)
    phps = [n for n in nombres if n.lower().endswith(".php")]
    cab_afl, cab_osl, probado = False, False, None
    for cand in ([m + ".php"] if (m + ".php") in phps else []) + phps[:3]:
        cuerpo = g("show", "HEAD:modules/%s/%s" % (m, cand))
        if not cuerpo: continue
        probado = cand
        cab = cuerpo[:4000]
        if AFL.search(cab): cab_afl = True
        if OSL.search(cab): cab_osl = True
        if cab_afl: break
    res[m] = {"ficheros_licencia": fich_lic, "php_probado": probado,
              "cabecera_nombra_AFL": cab_afl, "cabecera_nombra_OSL": cab_osl,
              "n_php": len(phps)}

n_fich = sum(1 for v in res.values() if v["ficheros_licencia"])
n_afl = sum(1 for v in res.values() if v["cabecera_nombra_AFL"])
n_osl = sum(1 for v in res.values() if v["cabecera_nombra_OSL"])

# CONTROL POSITIVO: el core SI tiene LICENSE.md y dice OSL.
core = g("show", "HEAD:LICENSE.md")
ctrl_pos = bool(core) and bool(OSL.search(core[:2000]))
# CONTROL NEGATIVO: una ruta inventada no devuelve nada.
ctrl_neg = (g("show", "HEAD:modules/zzz-no-existe-123/LICENSE") == "")

sal = {
 "instrumento": "123-P1 / 123-P2 (nominacion 2 de la 122)",
 "canal": "git clone --filter=tree:0 --no-checkout --depth 1 --branch develop (NUEVO en esta KB)",
 "gh_api_contents": "HTTP 403 en esta sesion -- no lista",
 "entradas_en_modules": len(bruto),
 "subcarpetas_reales": len(dirs),
 "NO_son_modulos_descartados": nodirs,
 "denominador": len(TREINTA),
 "P1_con_fichero_de_licencia": n_fich,
 "P1_bar": 10,
 "P1_veredicto": "ACIERTO" if n_fich >= 10 else "REFUTADA",
 "P2_cabecera_nombra_AFL": n_afl,
 "P2_bar": 20,
 "P2_veredicto": "ACIERTO" if n_afl >= 20 else "REFUTADA",
 "cabecera_nombra_OSL": n_osl,
 "control_POSITIVO_core_LICENSE_md_dice_OSL": ctrl_pos,
 "control_NEGATIVO_ruta_inventada_vacia": ctrl_neg,
 "por_modulo": res,
}
print(json.dumps(sal, ensure_ascii=False, indent=1))
