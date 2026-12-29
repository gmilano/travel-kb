#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lee la CONCESION DEL FICHERO de los repositorios nuevos del estrato de documento.
🔴 `111-D9`: barrido ANCHO de nombres -- incluye `LICENCE` (ortografia britanica) y `COPYING`,
   que la 111 estuvo a punto de publicar como "sin concesion".
🔴 `111-D2`/`111-D3`: la familia se resuelve en la REGION DE TITULO (2 lineas). Las funciones
   se EXTRAEN por `ast` de `pasada111_concesiones_v2.py` para no bifurcar el clasificador.
🔴 `Patron 166`: el campo `license` de la API se guarda y se COMPARA, nunca se publica solo.
🔴 `curl -sI` es 403 en este entorno desde hace 20 pasadas: se usa -s -o /dev/null -w '%{http_code}'.
"""
import ast, json, os, re, subprocess, sys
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
ok = all(familia(t)[0] == e for t, e in FIX)
for t, e in FIX:
    g = familia(t)[0]; print(f"  {'OK ' if g==e else 'MAL'} fixture esperado={e:<34} obtenido={g}")
if not ok: sys.exit("🔴 ABORTA: fixtures del clasificador")

NOMBRES = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt","COPYING",
 "COPYING.txt","COPYRIGHT","license","license.md","license.txt","licence","LICENSE-MIT",
 "LICENSE-APACHE","LICENSE.rst","MIT-LICENSE","MIT-LICENSE.txt","UNLICENSE","NOTICE","docs/LICENSE",
 "LICENSE_1_0.txt"]
RAMAS = ["main","master"]
REPOS = json.load(open("compose/pasada112_repos_a_leer.json", encoding="utf-8"))["repos"]

def pide(slug, rama, nombre):
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"
    p = subprocess.run(["curl","-s","-w","\n%{http_code}",url], capture_output=True, text=True, timeout=45)
    partes = p.stdout.rsplit("\n", 1)
    cod = partes[-1].strip() if len(partes) > 1 else ""
    return (partes[0] if cod == "200" else ""), cod

out, rutas_gastadas = [], 0
for r in REPOS:
    slug = r["slug"]; hallado = None
    for rama in RAMAS:
        for nombre in NOMBRES:
            txt, cod = pide(slug, rama, nombre); rutas_gastadas += 1
            if cod == "200" and txt.strip():
                hallado = (f"{rama}/{nombre}", txt); break
        if hallado: break
    if hallado:
        ruta, txt = hallado
        fam, via = familia(txt)
        reg = {"slug": slug, "aguja": r["aguja"], "estrellas": r["estrellas"],
               "pushed_at": r["pushed_at"], "lic_api": r["lic_api"], "ruta": ruta,
               "bytes": len(txt.encode()), "familia_fichero": fam, "via": via}
    else:
        reg = {"slug": slug, "aguja": r["aguja"], "estrellas": r["estrellas"],
               "pushed_at": r["pushed_at"], "lic_api": r["lic_api"], "ruta": None,
               "bytes": 0, "familia_fichero": f"SIN CONCESION EN {len(NOMBRES)*len(RAMAS)} RUTAS",
               "via": "-"}
    out.append(reg)
    print(f"  {reg['familia_fichero']:<34} {slug:<48} {str(reg['ruta']):<22} api={reg['lic_api']}")

# `Patron 166`: desacuerdos entre el FICHERO y la API, en las dos direcciones
desac = [r for r in out if r["ruta"] and r["lic_api"] and r["lic_api"] != "NOASSERTION"
         and not r["familia_fichero"].startswith(r["lic_api"].split("-")[0])]
print(f"\n=== rutas gastadas: {rutas_gastadas} · desacuerdos fichero/API: {len(desac)}")
for r in desac: print(f"  🔴 {r['slug']:<48} fichero={r['familia_fichero']:<20} api={r['lic_api']}")
json.dump({"nombres": NOMBRES, "ramas": RAMAS, "rutas_por_repo": len(NOMBRES)*len(RAMAS),
           "rutas_gastadas": rutas_gastadas, "lecturas": out,
           "desacuerdos_fichero_api": desac},
          open("compose/pasada112_concesiones.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("=== escrito compose/pasada112_concesiones.json")
