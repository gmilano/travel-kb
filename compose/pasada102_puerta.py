#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 102 (travel). Se corre ANTES del commit de contenido.

Comprueba lo que esta KB ha aprendido a comprobar, y NADA MAS -- `100-D7`/`101-D9`:
un chequeo por VOCABULARIO de ausencia o de relleno no puede funcionar en un corpus
cuyo ASUNTO es la ausencia y el relleno de licencias. Los cinco intentos de la 101
cazaron solo sus propios falsos positivos. Aqui se comprueba ESTRUCTURA y URLs.
"""
import re, os, sys, subprocess, collections

F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES = {"North America","EMEA","APAC","LATAM","Global"}
fallos, avisos = [], []

# --- 1. frontmatter y vocabulario CERRADO de region -------------------
for f in F:
    t = open(f, encoding="utf-8").read()
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m: fallos.append(f"{f}: SIN frontmatter"); continue
    fm = dict(re.findall(r'^(\w+):\s*(.+)$', m.group(1), re.M))
    for k in ("industry","region","updated"):
        if k not in fm: fallos.append(f"{f}: frontmatter sin `{k}`")
    if fm.get("industry") != "travel": fallos.append(f"{f}: industry={fm.get('industry')!r}")
    if fm.get("region") not in REGIONES:
        fallos.append(f"{f}: region={fm.get('region')!r} FUERA del vocabulario cerrado")
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', fm.get("updated","")):
        fallos.append(f"{f}: updated={fm.get('updated')!r} no es YYYY-MM-DD")
print(f"  1. frontmatter + vocabulario de region: {'✅' if not fallos else '🔴'}")

# --- 2. bloque regional de market.md ----------------------------------
t = open("intel/market.md", encoding="utf-8").read()
ln = t.split("\n")
if len([l for l in ln if l.strip() == "## Opportunities by region"]) != 1:
    fallos.append("market.md: `## Opportunities by region` no aparece exactamente 1 vez")
if [l for l in ln if l.strip() == "### Global"]:
    fallos.append("market.md: `### Global` NO debe existir en el bloque")
for r in ("North America","EMEA","APAC","LATAM"):
    n = len([l for l in ln if l.strip() == f"### {r}"])
    if n != 1: fallos.append(f"market.md: `### {r}` aparece {n} veces")
n102 = len([l for l in ln if l.startswith("### Añadido pasada 102")])
if n102 != 4: fallos.append(f"market.md: secciones `Añadido pasada 102` = {n102}, se esperan 4")
print(f"  2. bloque regional (4 regiones, sin `### Global`, 4 secciones nuevas): "
      f"{'✅' if n102 == 4 else '🔴'}")

# --- 3. CABECERA COMO DATO (la version que la 101 dejo funcionando al 3er intento)
GEN = {"repo","repositorio","nombre","name","licencia","license","licence","stars","estrellas",
       "descripcion","descripción","description","url","enlace","link","que es","qué es","tipo"}
def filas(t):
    ls = t.split("\n")
    for i, l in enumerate(ls):
        if not l.lstrip().startswith("|"): continue
        prev = ls[i-1].strip() if i else ""
        if not re.match(r'^\|?[\s:|-]*-{2,}[\s:|-]*\|?$', prev): continue
        cel = [c.strip().strip("*`").lower() for c in l.strip().strip("|").split("|")]
        if len(cel) >= 3 and all(c in GEN for c in cel if c):
            yield i+1, l
cab = [(f, i, l) for f in F for i, l in filas(open(f, encoding="utf-8").read())]
if cab:
    for f, i, l in cab: fallos.append(f"CABECERA COMO DATO {f}:{i} :: {l[:70]}")
print(f"  3. cabecera-como-dato en los 8 ficheros: {'✅ 0' if not cab else f'🔴 {len(cab)}'}")

# --- 4. toda URL de github EN UN ENLACE de las LINEAS AÑADIDAS, verificada ----
# 🔴 `102-D10`: la primera version de esta puerta localizaba "las secciones nuevas"
#    buscando la cadena `pasada 102`, que YA EXISTIA en market.md (el puntero que
#    dejo la 101). Devolvia medio corpus y se puso a verificar miles de URLs
#    heredadas. **La frontera de lo nuevo no se busca por contenido: se pregunta
#    al control de versiones.** Es la obligacion 120 al reves: la linea heredada no
#    sirve para localizar, y la CADENA heredada tampoco.
d = subprocess.run(["git","diff","-U0","--","*.md"], capture_output=True, text=True).stdout
urls = set()
for linea in d.split("\n"):
    if not linea.startswith("+"): continue
    for m in re.finditer(r'\]\(https://github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)\)', linea):
        urls.add(m.group(1).removesuffix(".git"))
print(f"  4. slugs enlazados en LINEAS AÑADIDAS: {len(urls)} -- verificando con ls-remote")
malos = []
for s_ in sorted(urls):
    r = subprocess.run(["git","ls-remote","--exit-code","-h",f"https://github.com/{s_}.git"],
                       capture_output=True, text=True)
    ok = r.returncode == 0
    print(f"       {'✅' if ok else '🔴'} {s_}")
    if not ok: malos.append(s_)
for s_ in malos: fallos.append(f"URL enlazada que NO resuelve: {s_}")

# --- 5. serie de ruido publicada --------------------------------------
RE_VIVA = re.compile(r'Serie de ruido\s*`?#(\d{1,3})')
vistos = sorted({int(m.group(1)) for f in F
                 for m in RE_VIVA.finditer(open(f, encoding="utf-8").read())})
if 42 not in vistos: fallos.append("serie de ruido #42 NO publicada")
print(f"  5. serie de ruido: maximo publicado #{max(vistos)} · #42 presente: "
      f"{'✅' if 42 in vistos else '🔴'}")

# --- 6. celdas de familia desnuda versionable, estado final ------------
import importlib.util
def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m
LEC = carga("compose/pasada102_lector_arreglado.py", "lecP")
res = LEC.censo(verbose=False)
print(f"  6. familia desnuda VERSIONABLE tras escribir: {res['desnudas_versionables_nuevo']} "
      f"(heredado {res['desnudas_versionables_viejo']})")

print("\n" + "="*72)
if fallos:
    print(f"🔴 PUERTA CERRADA: {len(fallos)} fallos")
    for x in fallos: print(f"   - {x}")
    sys.exit(1)
print("✅ PUERTA ABIERTA: 0 fallos")
for a in avisos: print(f"   ⚠️ {a}")
