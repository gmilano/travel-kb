#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 115: LEE LA CONCESION DEL FICHERO para `115-P1c`, `115-P2a`, `115-P3a/b`.
🔴 108-D2: el clasificador se EXTRAE por `ast` de `pasada111_concesiones_v2.py`, artefacto
   sellado: se lee, no se reescribe ni un byte. Encima van DOS operadores NUEVOS de esta pasada:
     - `remite()`  -> clase CONCESION POR REFERENCIA (`Patron 195`, nominacion 3 de la 114)
     - nombres NO COMERCIALES (`Patron 194`, nominacion 4), CON su tasa base 0 % declarada.
🔴 curl -sI es 403 en este entorno (16.o pase): -s -o /dev/null -w '%{http_code}'.
🔴 115-D3: 'mas de un fichero de concesion' NO es 'mas de una RUTA': main/LICENSE y
   master/LICENSE son EL MISMO FICHERO. Se deduplica por NOMBRE, no por ruta."""
import ast, concurrent.futures as cf, json, os, re, subprocess, sys, random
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
print(f"=== clasificador heredado EXTRAIDO por ast: {len(nodos)} nodos de {len(arbol.body)}")

# ---- OPERADOR NUEVO 1: CONCESION POR REFERENCIA (Patron 195) ----
REMISION = [
 re.compile(r'same\s+terms\s+as\s+(?:perl|ruby|python)', re.I),
 re.compile(r'same\s+terms\s+as\s+\w+\s+itself', re.I),
 re.compile(r'(?:see|refer\s+to|found\s+in)\s+the\s+LICEN[CS]E\s+(?:file\s+)?(?:of|in|at)\s+\S', re.I),
 re.compile(r'licen[cs]ed?\s+under\s+the\s+same\s+licen[cs]e\s+as', re.I),
 re.compile(r'^\s*(?:this\s+\w+\s+is\s+)?licen[cs]ed\s+under\s+the\s+[\w.\- ]{2,40}\s+licen[cs]e\.?\s*$', re.I|re.M),
]
def remite(txt):
    """REMITE sólo si NO concede: un MIT entero NO puede salir REMITE (control negativo)."""
    fam, _ = familia(txt)
    if fam and not any(k in fam.upper() for k in ("DESCONOC","NO CONCEDE","AVISO")):
        return False, None
    for rx in REMISION:
        m = rx.search(txt[:1200])
        if m: return True, m.group(0)[:90]
    return False, None

# ---- CONTROLES DEL OPERADOR (obligacion 140), ANTES de leer nada ----
MIT = ("MIT License\n\nCopyright (c) 2026 x\n\nPermission is hereby granted, free of charge, to any "
       "person obtaining a copy of this software and associated documentation files")
PERL = "This program is free software; you can redistribute it and/or\nmodify it under the same terms as Perl itself."
assert familia(MIT)[0] == "MIT", f"fixture MIT roto: {familia(MIT)}"
cn, _ = remite(MIT);  assert cn is False, "🔴 CONTROL NEGATIVO FALLA: un MIT entero se leyo como REMITE"
cp, frag = remite(PERL); assert cp is True, "🔴 CONTROL POSITIVO FALLA: 'same terms as Perl' no se leyo como REMITE"
print(f"=== CONTROL NEGATIVO (MIT entero ⇒ CONCEDE) PASA · CONTROL POSITIVO (Perl ⇒ REMITE «{frag}») PASA")

BASE = ["LICENSE","LICENSE.md","LICENSE.txt","LICENCE","LICENCE.md","COPYING","COPYING.txt",
        "license","license.md","license.txt","licence","LICENSE-MIT","LICENSE-APACHE",
        "MIT-LICENSE","UNLICENSE","LICENSE.rst"]
LGPL = ["COPYING.LESSER","COPYING.LIB","LICENSE.LGPL"]
NOCOM = ["LICENSE-PROSPERITY.md","LICENSE-PROSPERITY","LICENSE-NC","LICENSE-NC.md",
         "LICENSE-COMMERCIAL","LICENSE-COMMERCIAL.md","LICENSE-NONCOMMERCIAL"]   # Patron 194
NOMBRES = BASE + LGPL + NOCOM
RAMAS = ["main","master"]

objetivos = json.load(open("compose/pasada115_objetivos.json", encoding="utf-8"))
CONTROL_POS = "derf/Travel-Status-DE-HAFAS"      # DEBE salir REMITE (Patron 195)
CONTROL_NEG = "public-transport/hafas-client"    # ISC entero: DEBE salir CONCEDE, nunca REMITE
todos = sorted(set(objetivos["nuevos"] + objetivos["puentes"] + objetivos["muestra_corpus"]
                   + [CONTROL_POS, CONTROL_NEG]))
tareas = [(s, ra, n) for s in todos for ra in RAMAS for n in NOMBRES]
print(f"=== {len(todos)} slugs × {len(RAMAS)} ramas × {len(NOMBRES)} nombres = {len(tareas)} rutas")

def pide(a):
    slug, rama, nombre = a
    url = f"https://raw.githubusercontent.com/{slug}/{rama}/{nombre}"
    r = subprocess.run(["curl","-s","-o","-","-w","\n%{http_code}","--max-time","20",url],
                       capture_output=True, text=True)
    sal = r.stdout.rsplit("\n", 1)
    if len(sal) != 2 or not sal[1].strip().isdigit(): return None
    cod = int(sal[1].strip())
    if cod != 200: return None
    txt = sal[0]
    if len(txt) < 30: return None
    fam, via = familia(txt)
    rem, frag = remite(txt)
    return {"slug": slug, "ruta": f"{rama}/{nombre}", "nombre": nombre, "bytes": len(txt),
            "familia": fam, "via": via, "REMITE": rem, "fragmento": frag}

hall = {}
with cf.ThreadPoolExecutor(max_workers=24) as ex:
    for r in ex.map(pide, tareas):
        if r: hall.setdefault(r["slug"], []).append(r)
print(f"=== {sum(len(v) for v in hall.values())} ficheros leidos en {len(hall)} slugs")

# 115-D3: deduplicar por NOMBRE, no por ruta
for s, rs in hall.items():
    vistos = {}
    for r in sorted(rs, key=lambda x: x["ruta"]):
        vistos.setdefault(r["nombre"], r)
    hall[s] = {"ficheros": list(vistos.values()), "nombres_distintos": len(vistos),
               "rutas_totales": len(rs)}

pos = hall.get(CONTROL_POS, {}).get("ficheros", [])
neg = hall.get(CONTROL_NEG, {}).get("ficheros", [])
print(f"CONTROL POSITIVO `{CONTROL_POS}`: " +
      "; ".join(f"{f['ruta']} {f['bytes']}B fam={f['familia']} REMITE={f['REMITE']}" for f in pos))
print(f"CONTROL NEGATIVO `{CONTROL_NEG}`: " +
      "; ".join(f"{f['ruta']} {f['bytes']}B fam={f['familia']} REMITE={f['REMITE']}" for f in neg))
assert any(f["REMITE"] for f in pos), "🔴 el control positivo de dominio NO salio REMITE"
assert not any(f["REMITE"] for f in neg), "🔴 el control negativo de dominio salio REMITE"
json.dump({"hallazgos": hall, "nombres": NOMBRES, "ramas": RAMAS,
           "control_pos": CONTROL_POS, "control_neg": CONTROL_NEG,
           "objetivos": {k: (len(v) if isinstance(v, list) else v) for k, v in objetivos.items()}},
          open("compose/pasada115_concesiones.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("=== escrito compose/pasada115_concesiones.json")
