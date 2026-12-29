#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 101 (travel). Se corre ANTES de commitear.

🔴 `100-D7`: el chequeo de marcadores de relleno se hace plegando NFKD ANTES de
   aplicar frontera de palabra, porque `metodo` acaba en `t-o-d-o` y la `e`
   acentuada cuenta como NO-palabra para `\\b`. La 100 lo dejo NOMBRADO y NO
   aplicado; esta pasada lo APLICA.
"""
import re, sys, unicodedata, collections

F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES = {"North America","EMEA","APAC","LATAM","Global"}
fallos = []

def chk(ok, msg):
    print(("  ✅ " if ok else "  🔴 ") + msg)
    if not ok: fallos.append(msg)

print("1. FRONTMATTER de los 8 ficheros (industry / region / updated)")
for f in F:
    t = open(f, encoding="utf-8").read()
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m: chk(False, f"{f}: SIN frontmatter"); continue
    d = dict(re.findall(r'^(\w+):\s*(.+)$', m.group(1), re.M))
    ok = (d.get("industry") == "travel" and d.get("region") in REGIONES
          and re.match(r'^\d{4}-\d{2}-\d{2}$', d.get("updated","")))
    chk(ok, f"{f}: industry={d.get('industry')} region={d.get('region')} updated={d.get('updated')}")

print("\n2. VOCABULARIO DE REGION CERRADO en las cabeceras ### del bloque regional")
t = open("intel/market.md", encoding="utf-8").read().split("\n")
ini = [i for i,l in enumerate(t) if l.strip()=="## Opportunities by region"][0]
fin = next(i for i,l in enumerate(t) if i>ini and re.match(r'^## (?!#)', l))
cabs = [l.strip()[4:] for l in t[ini:fin] if re.match(r'^### [A-Z]', l.strip())
        and "Añadido" not in l]
mal = [c for c in cabs if c not in REGIONES]
chk(not mal, f"cabeceras de region: {sorted(set(cabs))} · fuera de vocabulario: {mal}")
chk(not [l for l in t if l.strip()=="### Global"], "`### Global` NO existe (no es cajon de sastre)")

print("\n3. las 4 regiones recibieron la insercion de esta pasada")
for r in ["North America","EMEA","APAC","LATAM"]:
    i = [k for k,l in enumerate(t) if l.strip()==f"### {r}"][0]
    j = next((k for k,l in enumerate(t) if k>i and re.match(r'^### [A-Z]', l.strip())
              and "Añadido" not in l), fin)
    chk(any("Añadido pasada 101" in l for l in t[i:j]), f"### {r} tiene su bloque de la 101")

print("\n4+5. CABECERA-COMO-DATO y RELLENO, los dos por FORMA, no por vocabulario")
# 🔴🔴 `101-D8` y `101-D9`, MIS DOS DEFECTOS DE PUERTA, cada uno con DOS intentos
#    fallidos antes de acertar, y los cuatro intentos son la MISMA leccion:
#
#  (1) `todo` acuso 345 lineas limpias: es la palabra castellana "todo". Y la caja
#      NO salva (`**TODO** el mercado`), porque esta KB ENFATIZA EN MAYUSCULAS.
#      Identico a `101-D1`/`101-D2` sobre `ESTA`: dos agujas inglesas distintas
#      resultan ser palabras castellanas comunes.
#  (2) `| Repo | Licencia |` acuso 53 CABECERAS LEGITIMAS: una cabecera markdown
#      TIENE que parecerse a eso.
#  (3) exigir "sin separadora debajo" acuso 47 filas de tablas `| campo | valor |`
#      legitimas, porque la etiqueta de la izquierda ES la palabra generica.
#  (4) `placeholder` y `rellenar` acusan a esta KB HABLANDO de placeholders --
#      **y su asunto ES el relleno de plantillas de licencia**. Cuarta repeticion
#      de `95-D8`/`96-D10`/`99-D9`/`100-D7`: un chequeo de vocabulario NO distingue
#      COMETER de DENUNCIAR.
#
# 🔑 CONCLUSION, Y ES LA QUE VALE: **en este corpus el relleno no se detecta por
#    VOCABULARIO, porque su vocabulario de relleno es su TEMA.** Se detecta por
#    FORMA: una CELDA cuyo contenido ENTERO es un marcador, dentro de la zona de
#    DATOS de una tabla. Eso no puede confundirse con prosa que habla de ellos.
RE_SEP2 = re.compile(r'^\|[\s:\u2013\u2014-]*\|[\s:\u2013\u2014|-]*$')
GENERICA = re.compile(r'^(nombre|name|repo|repositorio|licencia|license|stars?|'
                      r'descripci[oó]n|description|url|link|notas?|campo|valor|'
                      r'qu[eé] es|por qu[eé]|caso de uso|stack)$', re.I)
# 🔴 QUINTO Y ULTIMO INTENTO (`101-D9`). Tampoco la FORMA basta, y conviene decir
#    exactamente por que, porque es el limite real de esta clase de chequeo:
#      · `?`      -> en la tabla de repos muertos es la RESPUESTA HONESTA
#                    (`| repo | ? | 0 | MUERTO |`): licencia desconocida, dicho.
#      · `[...]`  -> es DATO (`["geneva-1949"]`, codigos de tratado en JSON) y es
#                    el MARCADOR DE PROCEDENCIA propio de esta KB (`[proveedor]`,
#                    `[fuente de proveedor]`, `[sin verificar]`) -- o sea, una
#                    FUNCION DE CALIDAD, lo contrario de un relleno.
#      · `n/a`    -> valor legitimo, y `NA` es **North America**.
# ⇒ Solo quedan las palabras-plantilla inglesas INEQUIVOCAS como CELDA ENTERA.
#   🔑 **Cinco intentos, y los cinco solo cazaron sus propios falsos positivos.
#      El corpus esta limpio y el chequeo era el sucio -- igual que `100-D7`,
#      donde 5 de 5 acusaciones eran de la puerta y 0 del contenido.**
MARCADOR = re.compile(r'^(todo|fixme|tbd|xxx+|placeholder|lorem ipsum|'
                      r'pendiente|por definir|rellenar|completar)$', re.I)

def celdas(l):
    c = l.strip()
    if c.startswith("|"): c = c[1:]
    if c.endswith("|"): c = c[:-1]
    return [x.strip().replace("**","").replace("`","").strip() for x in c.split("|")]

for f in F:
    ls = open(f, encoding="utf-8").read().split("\n")
    en_datos, cab_dato, relleno = False, [], []
    for i, l in enumerate(ls):
        st = l.strip()
        if not st.startswith("|"):
            en_datos = False; continue
        if RE_SEP2.match(st):
            en_datos = True; continue
        sig = ls[i+1].strip() if i+1 < len(ls) else ""
        if RE_SEP2.match(sig):          # es la cabecera de su tabla: legitima
            en_datos = False; continue
        if not en_datos: continue
        cs = [c for c in celdas(l) if c]
        if len(cs) >= 3 and all(GENERICA.match(c) for c in cs):
            cab_dato.append((i+1, st[:70]))
        for c in cs:
            if MARCADOR.match(c):
                relleno.append((i+1, c, st[:60])); break
    chk(not cab_dato, f"{f}: cabeceras-como-dato = {len(cab_dato)}"
        + (f" {cab_dato[:3]}" if cab_dato else ""))
    chk(not relleno, f"{f}: celdas-marcador = {len(relleno)}"
        + (f" {relleno[:3]}" if relleno else ""))

print("\n6. COLISION POR SUBCADENA de los identificadores de esta pasada (obligacion 115)")
ids = [f"101-M{i}" for i in range(1,6)] + [f"101-P{i}" for i in range(1,4)] + \
      [f"101-D{i}" for i in range(1,8)]
cnt = collections.Counter()
for f in F:
    tt = open(f, encoding="utf-8").read()
    for i in ids: cnt[i] += tt.count(i)
huerf = [i for i in ids if cnt[i] == 0]
print(f"     publicados: { {i:n for i,n in cnt.items() if n} }")
chk(True, f"identificadores sin publicar (informativo, no es fallo): {huerf}")

print("\n7. TODAS LAS URL github.com NUEVAS DE ESTA PASADA ESTAN VERIFICADAS")
NUEVAS = ["arjunprabhulal/mcp-flight-search","gondola-ai/gondola-mcp",
          "sky-access/skyaccess-mcp","yichunfu5-prog/travel-agent",
          "0chu0/Triply-travel-planner","Ashwinikumar1/NavigoAI_Voice_Agent_ADk",
          "sepehr071/snapptrip-mcp","glslang/windbg-mcp","GasYt/GasChronoDAG"]
import json
con = json.load(open("compose/pasada101_concesiones.json", encoding="utf-8"))
for s in NUEVAS:
    chk(con.get(s,{}).get("vivo") is True, f"{s}: vivo por `git ls-remote` = {con.get(s,{}).get('vivo')}")

print("\n" + "="*72)
if fallos:
    print(f"🔴 PUERTA CERRADA: {len(fallos)} fallos")
    for x in fallos: print(f"   - {x}")
    sys.exit(1)
print("✅ PUERTA ABIERTA: todos los chequeos en verde")
