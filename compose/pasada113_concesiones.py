#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lee la CONCESION DEL FICHERO de los 44 repositorios NUEVOS. `113-P3`: BARRIDO COMPLETO, sin
parar en el primer acierto, para que una DISYUNCION (`Patron 182`) sea visible.
🔴 `111-D9`/`112-D7`: barrido ANCHO -- `LICENCE` (ortografia britanica) y `COPYING` incluidos.
🔴 `111-D2`/`111-D3`: la familia se resuelve en la REGION DE TITULO. El clasificador se EXTRAE
   por `ast` de `pasada111_concesiones_v2.py`: artefacto sellado, no se reescribe (`108-D2`).
🔴 `Patron 166`: el campo `license` de la API se guarda y se COMPARA, nunca se publica solo.
🔴 `curl -sI` es 403 en este entorno desde hace 21 pasadas: -s -o /dev/null -w '%{http_code}'.
"""
import ast, concurrent.futures as cf, json, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(AQUI))
src = open(os.path.join(AQUI, "pasada111_concesiones_v2.py"), encoding="utf-8").read()
arbol = ast.parse(src)
QUIERO = {"TITULOS","CUERPO","NO_ES_CONCESION","titulo_region","familia"}
nodos = [n for n in arbol.body
         if (isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in QUIERO)
         or (isinstance(n, ast.FunctionDef) and n.name in QUIERO)]
ns = {"re": re}
exec(compile(ast.Module(body=nodos, type_ignores=[]), "pasada111_concesiones_v2.py", "exec"), ns)
familia = ns["familia"]
print(f"=== clasificador EXTRAIDO por ast: {len(nodos)} nodos de {len(arbol.body)}")

FIX = [("MIT License\n\nCopyright (c) 2026 x\n\nPermission is hereby granted, free of charge","MIT"),
 ("                    GNU GENERAL PUBLIC LICENSE\n                       Version 3, 29 June 2007\n\n  13. Use with the GNU Affero General Public License.","GPL-3.0"),
 ("                    GNU AFFERO GENERAL PUBLIC LICENSE\n                       Version 3, 19 November 2007","AGPL-3.0"),
 ("Copyright (C) 2011-2019 Doubango Telecom <https://www.doubango.org>","AVISO DE COPYRIGHT (no concede)")]
if not all(familia(t)[0] == e for t, e in FIX):
    for t, e in FIX: print(f"  esperado={e} obtenido={familia(t)[0]}")
    sys.exit("🔴 ABORTA: fixtures del clasificador")
print(f"=== {len(FIX)} fixtures del clasificador PASAN")

NOMBRES = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt","COPYING",
 "COPYING.txt","COPYRIGHT","license","license.md","license.txt","licence","LICENSE-MIT",
 "LICENSE-APACHE","LICENSE.rst","MIT-LICENSE","MIT-LICENSE.txt","UNLICENSE","NOTICE","docs/LICENSE",
 "LICENSE_1_0.txt"]
RAMAS = ["main","master"]
REPOS = json.load(open("compose/pasada113_repos_a_leer.json", encoding="utf-8"))["repos"]
print(f"=== {len(REPOS)} repositorios x {len(NOMBRES)} nombres x {len(RAMAS)} ramas = "
      f"{len(REPOS)*len(NOMBRES)*len(RAMAS)} rutas, SIN parar en el primer acierto")

def pide(args):
    slug, rama, nombre = args
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"
    try:
        p = subprocess.run(["curl","-s","-w","\n%{http_code}",url],
                           capture_output=True, text=True, timeout=45)
    except subprocess.TimeoutExpired:
        return slug, rama, nombre, "", "timeout"
    partes = p.stdout.rsplit("\n", 1)
    cod = partes[-1].strip() if len(partes) > 1 else ""
    return slug, rama, nombre, (partes[0] if cod == "200" else ""), cod

tareas = [(r["slug"], ra, n) for r in REPOS for ra in RAMAS for n in NOMBRES]
hall = {r["slug"]: [] for r in REPOS}
with cf.ThreadPoolExecutor(max_workers=24) as ex:
    for slug, rama, nombre, txt, cod in ex.map(pide, tareas):
        if cod == "200" and txt.strip():
            hall[slug].append({"ruta": f"{rama}/{nombre}", "familia": familia(txt)[0],
                               "via": familia(txt)[1], "bytes": len(txt)})

out, disy, sin_conc = [], [], []
for r in REPOS:
    hs = hall[r["slug"]]
    fams = sorted({h["familia"] for h in hs if "no concede" not in h["familia"]})
    reg = dict(r); reg["rutas_con_200"] = len(hs); reg["familias_leidas"] = fams
    reg["ficheros"] = hs
    reg["concesion"] = " O ".join(fams) if len(fams) > 1 else (fams[0] if fams else "SIN CONCESION")
    reg["acuerdo_api"] = (r["lic_api"] in fams) if (r["lic_api"] and fams) else None
    out.append(reg)
    if len(fams) > 1: disy.append(reg)
    if not fams: sin_conc.append(r["slug"])

print(f"\n{'repo':<48}{'leida':<26}{'API':<14}{'rutas':>6}")
print("-"*96)
for r in sorted(out, key=lambda x: -x["estrellas"]):
    print(f"{r['slug']:<48}{r['concesion']:<26}{str(r['lic_api'] or '-'):<14}{r['rutas_con_200']:>6}")
print(f"\n=== `113-P3a` DISYUNCIONES (dos familias con 200 las dos): {len(disy)} de {len(REPOS)}")
for d in disy: print(f"    🥇 {d['slug']}: {d['familias_leidas']} (API: {d['lic_api']})")
print(f"=== SIN CONCESION en {len(NOMBRES)*len(RAMAS)} rutas: {len(sin_conc)} de {len(REPOS)}")
for s in sin_conc: print(f"    🔴 {s}")
desac = [r for r in out if r["acuerdo_api"] is False]
print(f"=== `Patron 166` desacuerdos fichero/API: {len(desac)}")
for r in desac: print(f"    ⚠️ {r['slug']}: fichero={r['concesion']} API={r['lic_api']}")
json.dump({"lecturas": out, "disyunciones": [d["slug"] for d in disy], "sin_concesion": sin_conc,
  "desacuerdos_api": [{"slug": r["slug"], "fichero": r["concesion"], "api": r["lic_api"]} for r in desac],
  "nombres_barridos": NOMBRES, "ramas": RAMAS, "sin_parar_en_el_primer_acierto": True,
  "rutas_totales": len(tareas)},
 open("compose/pasada113_concesiones.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
