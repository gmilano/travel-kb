#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`114-P1d` + `114-P3`: lee la CONCESION DEL FICHERO.
🔴 `Patron 187` / nominacion 4 de la 113: la lista de nombres INCLUYE `COPYING.LESSER`,
   `COPYING.LIB`, `LICENSE.LESSER`, `LICENSE.LGPL`, `COPYING.LGPL` -- los que faltaban cuando
   `113-D3` publico GPL-3.0 donde la concesion es LGPL-3.0.
🔴 `Patron 186` / nominacion 5: se resuelve `MIT No Attribution` -> `MIT-0` por TITULO.
🔴 `108-D2`: el clasificador se EXTRAE por `ast` de `pasada111_concesiones_v2.py`, artefacto
   sellado: se lee, no se reescribe ni un byte.
🔴 `curl -sI` es 403 en este entorno: -s -o /dev/null -w '%{http_code}'.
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
familia_base = ns["familia"]
print(f"=== clasificador EXTRAIDO por ast: {len(nodos)} nodos de {len(arbol.body)}")

# --- Patron 186: resolucion de TITULO para variantes nombradas, ENCIMA del heredado ---
TITULO_VARIANTE = [
  (re.compile(r'^\s*MIT\s+No\s+Attribution', re.I|re.M), "MIT-0"),
  (re.compile(r'^\s*The\s+Unlicense', re.I|re.M), "Unlicense"),
  (re.compile(r'GNU\s+LESSER\s+GENERAL\s+PUBLIC\s+LICENSE', re.I), None),  # deja al heredado
]
def familia(txt):
    for rx, fam in TITULO_VARIANTE:
        if fam and rx.search(txt[:400]):
            return fam, "titulo-variante(Patron 186)"
    return familia_base(txt)

FIX = [("MIT License\n\nCopyright (c) 2026 x\n\nPermission is hereby granted, free of charge","MIT"),
 ("                    GNU GENERAL PUBLIC LICENSE\n                       Version 3, 29 June 2007\n\n  13. Use with the GNU Affero General Public License.","GPL-3.0"),
 ("                    GNU AFFERO GENERAL PUBLIC LICENSE\n                       Version 3, 19 November 2007","AGPL-3.0"),
 ("Copyright (C) 2011-2019 Doubango Telecom <https://www.doubango.org>","AVISO DE COPYRIGHT (no concede)"),
 # fixture NUEVO de esta pasada (Patron 186):
 ("MIT No Attribution\n\nCopyright 2026 x\n\nPermission is hereby granted, free of charge","MIT-0")]
malas = [(t,e,familia(t)[0]) for t,e in FIX if familia(t)[0] != e]
if malas:
    for t,e,g in malas: print(f"  esperado={e} obtenido={g}")
    sys.exit("🔴 ABORTA: fixtures del clasificador")
print(f"=== {len(FIX)} fixtures PASAN (la 5a es NUEVA: MIT No Attribution -> MIT-0)")

NOMBRES_BASE = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","LICENCE.txt","COPYING",
 "COPYING.txt","COPYRIGHT","license","license.md","license.txt","licence","LICENSE-MIT",
 "LICENSE-APACHE","LICENSE.rst","MIT-LICENSE","MIT-LICENSE.txt","UNLICENSE","NOTICE","docs/LICENSE",
 "LICENSE_1_0.txt"]
NOMBRES_LGPL = ["COPYING.LESSER","COPYING.LIB","LICENSE.LESSER","LICENSE.LGPL","COPYING.LGPL"]  # Patron 187
RAMAS = ["main","master"]

NUEVOS = [r["slug"] for r in json.load(open("compose/pasada114_repos_a_leer.json"))["repos"]]
GPL = json.load(open("compose/pasada114_gpl_slugs.json"))["slugs"]
CONTROL_POS = "marcplouhinec/opentravelmate"   # 113-D3: DEBE dar COPYING(GPL) + COPYING.LESSER(LGPL)
CONTROL_NEG = "public-transport/hafas-client"  # concesion unica ISC: DEBE dar UNA sola familia

tareas = []
for s in NUEVOS + [CONTROL_POS, CONTROL_NEG]:
    tareas += [(s, ra, n) for ra in RAMAS for n in NOMBRES_BASE + NOMBRES_LGPL]
for s in GPL:                                   # 114-P3: solo los nombres que deciden LGPL + control
    tareas += [(s, ra, n) for ra in RAMAS for n in NOMBRES_LGPL + ["COPYING","LICENSE"]]
print(f"=== {len(tareas)} rutas ({len(NUEVOS)} nuevos + 2 controles + {len(GPL)} GPL-*), "
      f"SIN parar en el primer acierto")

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

hall = {}
with cf.ThreadPoolExecutor(max_workers=28) as ex:
    for slug, rama, nombre, txt, cod in ex.map(pide, tareas):
        if cod == "200" and txt.strip():
            fam, via = familia(txt)
            hall.setdefault(slug, []).append({"ruta": f"{rama}/{nombre}", "familia": fam,
                                              "via": via, "bytes": len(txt)})
json.dump({"hallazgos": hall, "nombres_base": NOMBRES_BASE, "nombres_lgpl": NOMBRES_LGPL,
           "nuevos": NUEVOS, "gpl": GPL, "control_pos": CONTROL_POS, "control_neg": CONTROL_NEG},
          open("compose/pasada114_concesiones.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"=== escrito compose/pasada114_concesiones.json ({len(hall)} slugs con >=1 fichero)")
