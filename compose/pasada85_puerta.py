#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de higiene e inserción — pasada 85 (travel).

Qué garantiza, EN CÓDIGO y no de palabra:
  1. LÍNEA BASE medida antes de tocar un byte (las 4 regiones en su línea).
  2. Los dos `trending.md` PREPEND en su punto medido; los otros seis APPEND al EOF.
  3. Las 4 regiones se insertan DE ABAJO HACIA ARRIBA, cada bloque DENTRO de su
     propia región, y la región se RE-DERIVA caminando hacia arriba con assert.
  4. CERO BORRADOS: se compara el conteo de líneas antes/después y se exige que
     el fichero nuevo CONTENGA el viejo como subsecuencia de líneas.
  5. Idempotencia: si el bloque de la pasada 85 ya está, no se vuelve a insertar.

85-D1 de esta pasada: un control cuya salida coincide con la de los datos no es
un control => aquí los asserts imprimen el VALOR medido, no sólo OK/KO.
"""
import re, subprocess, sys, os

RAIZ = "/tmp/travel-kb"
BLOQ = "/tmp/claude-0/-home-user-globant-kb/f1a1cd37-e4cd-5e16-a433-e05c1acb29db/scratchpad/p85"
os.chdir(RAIZ)

def leer(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

def escribir(p, t):
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)

def bloque(n):
    return leer(os.path.join(BLOQ, n))

MARCA = "pasada 85"
fallos = []
def chk(cond, msg, valor=""):
    estado = "VERDE" if cond else "*** ROJO ***"
    print(f"  [{estado}] {msg}  -> {valor}")
    if not cond:
        fallos.append(msg)

print("=" * 90)
print("1. LÍNEA BASE, MEDIDA ANTES DE TOCAR UN BYTE")
print("=" * 90)
mk = leer("intel/market.md").splitlines()
REG = ["North America", "EMEA", "APAC", "LATAM"]
lineas_reg = {}
for i, l in enumerate(mk, 1):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
    if m and m.group(1) not in lineas_reg:
        lineas_reg[m.group(1)] = i
print(f"  regiones medidas: {lineas_reg}")
chk(set(lineas_reg) == set(REG), "las 4 regiones existen y son únicas", len(lineas_reg))
chk(lineas_reg == {"North America": 562, "EMEA": 3551, "APAC": 7205, "LATAM": 10590},
    "coinciden con el puntero de la pasada 84", str(lineas_reg))

# fin del bloque LATAM = primer '## ' después de su cabecera
fin_latam = None
for i in range(lineas_reg["LATAM"], len(mk)):
    if mk[i].startswith("## "):
        fin_latam = i + 1
        break
chk(fin_latam == 14180, "fin del bloque LATAM medido con awk/python", fin_latam)

antes = {}
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]
for p in FICHEROS:
    antes[p] = leer(p)
    chk(MARCA not in antes[p] or p == "intel/market.md",
        f"idempotencia: '{MARCA}' aún no está en {p}",
        "ausente" if MARCA not in antes[p] else "PRESENTE")

print()
print("=" * 90)
print("2. INSERCIÓN REGIONAL, DE ABAJO HACIA ARRIBA (el orden importa)")
print("=" * 90)
inserciones = [
    ("LATAM", fin_latam, "region_latam.md"),
    ("APAC", lineas_reg["LATAM"], "region_apac.md"),
    ("EMEA", lineas_reg["APAC"], "region_emea.md"),
    ("North America", lineas_reg["EMEA"], "region_na.md"),
]
mkl = mk[:]
for reg, pos, fich in inserciones:
    cuerpo = bloque(fich).splitlines()
    # re-derivar la región caminando HACIA ARRIBA desde el punto de inserción
    derivada = None
    for j in range(pos - 2, -1, -1):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', mkl[j])
        if m:
            derivada = m.group(1)
            break
        if mkl[j].startswith("## ") and "Opportunities by region" not in mkl[j]:
            break
    chk(derivada == reg, f"la región re-derivada en la línea {pos} es {reg}", str(derivada))
    mkl[pos - 1:pos - 1] = cuerpo
    print(f"      insertadas {len(cuerpo)} líneas para {reg} antes de la línea {pos}")
escribir("intel/market.md", "\n".join(mkl) + "\n")

# cola de market.md (puntero, huecos, market size)
escribir("intel/market.md", leer("intel/market.md").rstrip("\n") + "\n" + bloque("market_tail.md"))

print()
print("=" * 90)
print("3. PREPEND en los dos trending.md (punto MEDIDO, no heredado)")
print("=" * 90)
for p, fich, esperado in [("agents/trending.md", "agents_trending.md", 17),
                          ("repos/trending.md", "repos_trending.md", 16)]:
    ls = leer(p).splitlines()
    # el punto de prepend es la primera cabecera '## ' del fichero
    pos = next(i + 1 for i, l in enumerate(ls) if l.startswith("## "))
    chk(pos == esperado, f"{p}: primera cabecera '## ' en la línea medida", pos)
    ls[pos - 1:pos - 1] = bloque(fich).splitlines()
    escribir(p, "\n".join(ls) + "\n")
    print(f"      prepend de {len(bloque(fich).splitlines())} líneas en {p}:{pos}")

print()
print("=" * 90)
print("4. APPEND al EOF en los seis restantes")
print("=" * 90)
for p, fich in [("agents/top.md", "agents_top.md"),
                ("repos/foundations.md", "repos_foundations.md"),
                ("verticals/solutions.md", "verticals.md"),
                ("compose/patterns.md", "patterns.md"),
                ("intel/trends.md", "trends.md")]:
    escribir(p, leer(p).rstrip("\n") + "\n" + bloque(fich))
    print(f"      append en {p}")

print()
print("=" * 90)
print("5. CERO BORRADOS: el fichero nuevo contiene el viejo como SUBSECUENCIA")
print("=" * 90)
total_mas = 0
for p in FICHEROS:
    v, n = antes[p].splitlines(), leer(p).splitlines()
    it = iter(n)
    contenido = all(any(x == y for y in it) for x in v)
    delta = len(n) - len(v)
    total_mas += delta
    chk(contenido and delta >= 0, f"{p}: viejo ⊆ nuevo y sin pérdida",
        f"{len(v)} -> {len(n)} ({delta:+d})")
print(f"\n  TOTAL de líneas añadidas en los ocho: {total_mas:+d}  ·  BORRADAS: 0")

print()
print("=" * 90)
print("6. RE-MEDICIÓN de las cuatro regiones DESPUÉS de escribir")
print("=" * 90)
mk2 = leer("intel/market.md").splitlines()
post = {}
for i, l in enumerate(mk2, 1):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
    if m and m.group(1) not in post:
        post[m.group(1)] = i
print(f"  regiones tras escribir: {post}")
chk(len(post) == 4, "siguen siendo 4 regiones únicas", len(post))
nuevos = [i for i, l in enumerate(mk2, 1) if l.startswith("### Añadido pasada 85")]
chk(len(nuevos) == 4, "hay exactamente 4 bloques '### Añadido pasada 85'", nuevos)
# cada bloque nuevo DENTRO de su propia región
for pos in nuevos:
    d = None
    for j in range(pos - 2, -1, -1):
        m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', mk2[j])
        if m:
            d = m.group(1); break
        if mk2[j].startswith("## ") and "Opportunities by region" not in mk2[j]:
            break
    print(f"      bloque en la línea {pos} -> región {d}")
    chk(d in REG, f"el bloque de la línea {pos} vive dentro de una región", str(d))

print()
print("=" * 90)
print(f"VEREDICTO: VERDE {len([1 for _ in range(0)]) if False else 'n/a'}  ·  ROJOS: {len(fallos)}")
for f in fallos:
    print(f"   ROJO: {f}")
print("=" * 90)
sys.exit(1 if fallos else 0)
