#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de higiene -- pasada 94 (travel).

Obligacion 96: UNA PASADA QUE ANYADE UN CHEQUEO PREDICE SUS ROJOS DESDE EL CHEQUEO
NUEVO. El chequeo NUEVO de esta pasada es el 12 (obligacion 110 hecha codigo).
`94-P6` predijo >= 1 rojo del chequeo 12 por un mecanismo NOMBRADO.

Obligacion 11 (`retail` `89-D1`): nunca `grep -c ... || echo 0`.
Obligacion 113 (`93-D7`): toda edicion se ancla con un conteo de coincidencias.
"""
import re, subprocess, sys, collections

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]
BASE = "6e2cf4c"          # el commit DEL SELLO: todo lo de esta pasada es posterior
rojo, verde = [], []

def ok(n, msg):  verde.append(f"{n}. {msg}")
def ko(n, msg):  rojo.append(f"{n}. {msg}")

def diff_nuevas(path):
    """Lineas ANYADIDAS por esta pasada en `path`, contra el commit del sello."""
    r = subprocess.run(["git", "diff", "-U0", BASE, "--", path],
                       capture_output=True, text=True)
    return [l[1:] for l in r.stdout.split("\n")
            if l.startswith("+") and not l.startswith("+++")]

def numstat():
    r = subprocess.run(["git", "diff", "--numstat", BASE, "--"] + FILES,
                       capture_output=True, text=True)
    out = {}
    for l in r.stdout.strip().split("\n"):
        if not l.strip(): continue
        a, d, p = l.split("\t")
        out[p] = (int(a), int(d))
    return out

print("=" * 96)
print("PUERTA DE HIGIENE -- pasada 94 (travel).  base = commit del sello", BASE)
print("=" * 96)

# --- 1. CERO BORRADOS en los ocho ------------------------------------------
ns = numstat()
borrados = {p: d for p, (a, d) in ns.items() if d > 0}
if borrados:
    ko(1, f"BORRADOS en ficheros de contenido: {borrados}")
else:
    ok(1, f"CERO borrados en los {len(ns)} ficheros tocados "
          f"(+{sum(a for a, _ in ns.values())} lineas, -0)")

# --- 2. fronteras y ancla unica --------------------------------------------
mk = open("intel/market.md", encoding="utf-8").read().split("\n")
anclas = [i + 1 for i, l in enumerate(mk) if l.strip() == "## Opportunities by region"]
if len(anclas) != 1:
    ko(2, f"`## Opportunities by region` aparece {len(anclas)} veces, debe ser 1")
else:
    reg = {}
    for i, l in enumerate(mk):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
        if m and m.group(1) not in reg:
            reg[m.group(1)] = i + 1
    glob = next((i + 1 for i, l in enumerate(mk)
                 if l.startswith("## Posicionamiento Globant")), None)
    ok(2, f"ancla unica en {anclas[0]}; fronteras MEDIDAS: "
          f"NA {reg['North America']} - EMEA {reg['EMEA']} - APAC {reg['APAC']} - "
          f"LATAM {reg['LATAM']} - Globant {glob}; total {len(mk):,} lineas")

# --- 3. guarda de idempotencia: UNA cabecera de la 94 por region ------------
mal = []
for r in ("North America", "EMEA", "APAC", "LATAM"):
    cab = f"### Añadido pasada 94 (2026-12-28) — {r}:"
    n = sum(1 for l in mk if cab in l)
    if n != 1:
        mal.append((r, n))
if mal:
    ko(3, f"cabeceras de region de la 94 con conteo != 1: {mal}")
else:
    ok(3, "las CUATRO cabeceras regionales de la 94 aparecen EXACTAMENTE una vez")

# --- 4. vocabulario de region CERRADO --------------------------------------
fm = open("intel/market.md", encoding="utf-8").read().split("---")[1]
m = re.search(r'region:\s*(.+)', fm)
validas = {"North America", "EMEA", "APAC", "LATAM", "Global"}
declaradas = {x.strip() for x in (m.group(1) if m else "").split("|")}
if declaradas - validas:
    ko(4, f"valores de `region:` fuera del vocabulario cerrado: {declaradas - validas}")
else:
    ok(4, f"`region:` dentro del vocabulario CERRADO -> {sorted(declaradas)}")

# --- 5. serie de ruido #34 unica y sin colision -----------------------------
todo = "\n".join(open(p, encoding="utf-8").read() for p in FILES)
ids = [int(x) for x in re.findall(r'[Ss]erie de ruido[^0-9#]{0,12}#(\d+)', todo)]
viva = [i for i in ids if i < 200]           # la linea viva es #10..#34; #238 es la ABANDONADA
if 34 not in viva:
    ko(5, "la serie de ruido #34 no esta escrita en ningun fichero")
elif max(viva) != 34:
    ko(5, f"el maximo de la linea viva es #{max(viva)}, deberia ser #34")
else:
    ok(5, f"serie de ruido #34 presente; linea viva #{min(viva)}..#{max(viva)}, "
          f"{viva.count(34)} mencion/es de #34")

# --- 6. append-only: la historia de los dos trending sigue intacta ----------
for p, hito in (("agents/trending.md", "## 2026-12-28 — pasada 93:"),
                ("repos/trending.md", "## 2026-12-28 — pasada 93:")):
    s = open(p, encoding="utf-8").read()
    i94 = s.find("## 2026-12-28 — pasada 94:")
    i93 = s.find(hito)
    if i93 < 0:
        ko(6, f"{p}: la seccion de la 93 ha DESAPARECIDO -- append-only roto")
    elif not (0 <= i94 < i93):
        ko(6, f"{p}: la 94 no esta POR ENCIMA de la 93 (94@{i94}, 93@{i93})")
    else:
        ok(6, f"{p}: la 94 ({i94}) precede a la 93 ({i93}); historia intacta debajo")

# --- 10. OBLIGACION 112: cada porcentaje emparejado con SU propia fraccion ---
# `93-D5`/`93-D6`: no basta con que HAYA una fraccion en la linea; debe ser LA SUYA.
sosp = []
for p in FILES:
    for l in diff_nuevas(p):
        for mm in re.finditer(r'(\d+)/(\d+)\s*=\s*(\d+)[.,](\d+)\s*%', l):
            num, den, ent, dec = (int(mm.group(1)), int(mm.group(2)),
                                  mm.group(3), mm.group(4))
            real = 100.0 * num / den if den else None
            dicho = float(f"{ent}.{dec}")
            if real is None or abs(real - dicho) > 0.011:
                sosp.append((p, f"{num}/{den} = {dicho} % (real {real:.2f} %)"))
if sosp:
    ko(10, f"proporciones cuya fraccion NO cuadra con su porcentaje: {sosp[:6]}")
else:
    ok(10, "toda proporcion NUEVA con forma `n/d = x %` cuadra con SU PROPIA fraccion")

# --- 12. CHEQUEO NUEVO (obligacion 110): clase de permiso -> identificador + direccion
CLASES = ["permisiva de hecho", "restrictiva de hecho", "no comercial",
          "uso comercial", "redistribucion", "redistribución"]
DIRECCION = ["hacia", "en contra", "xor", "prohib", "admite", "exige", "permite"]
def tiene_identificador(l):
    return bool(re.search(r'`[^`]+`', l))
def lineas_nuevas_por_numero(path):
    """`94-D2`: identificar una linea NUEVA por su CONTENIDO arrastra parrafos
    de OTRAS pasadas, porque `|---|---|` es identico en todo un fichero
    append-only de 20.000 lineas (la familia de `93-D7`, al reves). Se leen
    los NUMEROS de linea de las cabeceras de hunk y se acabo la ambiguedad."""
    r = subprocess.run(["git", "diff", "-U0", BASE, "--", path],
                       capture_output=True, text=True)
    nums = set()
    for l in r.stdout.split("\n"):
        m = re.match(r'^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@', l)
        if m:
            ini = int(m.group(1)); cnt = int(m.group(2) or 1)
            nums.update(range(ini, ini + cnt))
    return nums

def parrafos_nuevos(path):
    """OBLIGACION 95 (`90-D2`) APLICADA AL PROPIO CHEQUEO: la unidad es la
    EXPRESION (el parrafo), NO la linea. La primera version de este chequeo
    media por linea y produjo 2 de 5 rojos que eran FRAGMENTOS DE LINEA
    PLEGADA -- el defecto `94-D1`, cazado por el chequeo sobre si mismo."""
    nuevas = lineas_nuevas_por_numero(path)      # `94-D2`: POR POSICION, no por contenido
    if not nuevas:
        return []
    out, cur = [], []
    for i, l in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if l.strip():
            cur.append((i, l))
        else:
            if cur and any(n in nuevas for n, _ in cur):
                out.append(" ".join(x for _, x in cur))
            cur = []
    if cur and any(n in nuevas for n, _ in cur):
        out.append(" ".join(x for _, x in cur))
    return out

fallos12 = []
for p in FILES:
    for expr in parrafos_nuevos(p):
        lf = expr.lower()
        if any(c in lf for c in CLASES):
            if not (tiene_identificador(expr) and any(d in lf for d in DIRECCION)):
                fallos12.append((p, expr.strip()[:96]))
print()
print("-" * 96)
print("CHEQUEO 12 (NUEVO, obligacion 110) -- toda CLASE DE PERMISO nombra su")
print("IDENTIFICADOR y la DIRECCION de la restriccion en la MISMA expresion")
print("-" * 96)
if fallos12:
    ko(12, f"{len(fallos12)} expresion/es publican una clase de permiso sin identificador "
           f"o sin direccion")
    for p, l in fallos12[:8]:
        print(f"  🔴 {p}: {l}")
else:
    ok(12, "toda clase de permiso NUEVA nombra identificador y direccion")

print()
print("=" * 96)
for v in verde: print("  ✅", v)
for r in rojo:  print("  🔴", r)
print("=" * 96)
print(f"VERDE {len(verde)} - ROJO {len(rojo)}")
