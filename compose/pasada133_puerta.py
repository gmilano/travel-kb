#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 (travel) — PUERTA DE HIGIENE. Todo medido con script, nunca a ojo."""
import re, sys, collections

FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
CERRADO = {"North America","EMEA","APAC","LATAM","Global"}
fallos = []

print("=== 1. FRONTMATTER y vocabulario CERRADO del campo `region` ===")
for f in FICHEROS:
    t = open(f, encoding="utf-8").read()
    if not t.startswith("---\n"):
        fallos.append(f"{f}: sin frontmatter"); print(f"  🔴 {f}: SIN frontmatter"); continue
    fm = t.split("---",2)[1]
    ind = re.search(r'^industry:\s*(.+)$', fm, re.M)
    reg = re.search(r'^region:\s*(.+)$', fm, re.M)
    upd = re.search(r'^updated:\s*(.+)$', fm, re.M)
    r = reg.group(1).strip() if reg else None
    ok = r in CERRADO
    if not ok: fallos.append(f"{f}: region fuera del vocabulario: {r}")
    print(f"  {'✅' if ok else '🔴'} {f:24s} industry={ind.group(1).strip() if ind else '?':8s} "
          f"region={r!s:14s} updated={upd.group(1).strip() if upd else '?'}")

print("\n=== 2. `### Global` NO debe existir en intel/market.md ===")
n = len(re.findall(r'^### Global\s*$', open("intel/market.md",encoding="utf-8").read(), re.M))
print(f"  {'✅' if n==0 else '🔴'} cabeceras `### Global` = {n}")
if n: fallos.append("### Global creado")

print("\n=== 3. variantes FUERA del vocabulario cerrado, como cabecera de region ===")
mal = collections.Counter()
for f in FICHEROS:
    for m in re.finditer(r'^###\s+([A-Za-z][A-Za-z ./-]{2,24})\s*$', open(f,encoding="utf-8").read(), re.M):
        v = m.group(1).strip()
        if v.lower() in {"latam","europe","brazil","brasil","asia","emea","apac",
                         "north america","global","south america","africa","mexico","chile"} and v not in CERRADO:
            mal[v] += 1
print(f"  {'✅' if not mal else '🔴'} variantes fuera de vocabulario = {sum(mal.values())} {dict(mal) or ''}")
if mal: fallos.append(f"variantes: {dict(mal)}")

print("\n=== 4. cabeceras de tabla HUERFANAS y filas de EJEMPLO en el bloque nuevo ===")
PLANTILLA = re.compile(r'\|\s*(Nombre|Repo|Licencia|Name|License|Agente|Plataforma|xxx|TBD|'
                       r'ejemplo|example|placeholder)\s*\|\s*(Repo|Licencia|License|URL|\.\.\.)\s*\|', re.I)
huerf = 0
for f in FICHEROS:
    lineas = open(f, encoding="utf-8").read().splitlines()
    for i, l in enumerate(lineas):
        if not l.lstrip().startswith("|"): continue
        if PLANTILLA.search(l):
            sig = lineas[i+1] if i+1 < len(lineas) else ""
            # una cabecera legitima va seguida de la fila de guiones
            if not re.match(r'^\s*\|[\s:|-]+\|\s*$', sig):
                huerf += 1; print(f"      🔴 {f}:{i+1}: {l[:80]}")
print(f"  {'✅' if huerf==0 else '🔴'} cabeceras huerfanas / filas de ejemplo = {huerf}")
if huerf: fallos.append("cabeceras huerfanas")

print("\n=== 5. en el BLOQUE NUEVO de esta pasada: toda fila de repo con licencia lleva URL ===")
# 🔴 `133-D6`: la primera version de esta comprobacion barria los OCHO ficheros ENTEROS y
# marcaba 103 filas PREEXISTENTES -- tablas de analisis de bytes, y filas que citan el slug
# entre comillas invertidas sin enlazarlo. El bar de calidad es sobre LO QUE ESTA PASADA
# ESCRIBE, asi que el alcance correcto es el DIFF, no el fichero.
import subprocess
d = subprocess.run(["git","diff","-U0","--","."], capture_output=True, text=True).stdout
nuevas = [l[1:] for l in d.splitlines() if l.startswith("+") and not l.startswith("+++")]
LICENCIA = re.compile(r'\*\*(MIT|Apache-2\.0|GPL-3\.0|BSD-3|MPL-2\.0|CC0|CC-BY-4\.0|EUPL-1\.2|LGPL)\*\*')
# una FILA DE REPO es la que nombra un repo; se reconoce porque trae un slug owner/repo
SLUG = re.compile(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+')
sinurl = 0
for l in nuevas:
    if not l.lstrip().startswith("|"): continue
    if not LICENCIA.search(l): continue
    if not SLUG.search(l): continue          # tabla de analisis, no fila de repo
    if "github.com/" not in l:
        sinurl += 1; print(f"      🔴 {l[:100]}")
print(f"  {'✅' if sinurl==0 else '🔴'} filas de repo con licencia y SIN URL (solo lo nuevo) = {sinurl}  "
      f"[{len(nuevas)} lineas nuevas examinadas]")
if sinurl: fallos.append("fila de licencia sin URL en el bloque nuevo")

print("\n=== 6. serie de ruido #73 publicada UNA sola vez ===")
tot = sum(len(re.findall(r'[Ss]erie de ruido #73', open(f,encoding="utf-8").read())) for f in FICHEROS)
donde = [f for f in FICHEROS if re.search(r'[Ss]erie de ruido #73', open(f,encoding="utf-8").read())]
print(f"  {'✅' if tot==1 else '🔴'} menciones = {tot} en {donde}")
if tot != 1: fallos.append(f"serie de ruido publicada {tot} veces")

print("\n=== 7. `travel` NO tiene Makefile (no inventar controles) ===")
import os
print(f"  {'✅' if not os.path.exists('Makefile') else '🔴'} Makefile presente = {os.path.exists('Makefile')}")

print("\n" + ("🔴 PUERTA: " + "; ".join(fallos) if fallos else "✅ PUERTA: TODO PASA"))
sys.exit(1 if fallos else 0)
