#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 129 (travel) -- insercion de los 8 ficheros de contenido.

🔴 `128-D3`: las anclas NO se heredan. Se MIDEN aqui, inmediatamente antes de
escribir, y las de market.md se aplican DE ABAJO ARRIBA para que una insercion
no corra el ancla de la siguiente.

Test de integridad: multiplicidad de lineas (`127-D8`), NO `--numstat`.

🔴 ESTA PASADA HACE UNA CORRECCION EN SITIO, declarada y enumerada: la celda de
`mak4lab/aphis-pet-travel-data` en `intel/market.md` bajo la cabecera «concesion
leida del fichero» dice CC-BY citando los bytes del CC0 canonico (`129-P1`).
Por eso en `intel/market.md` se ESPERA exactamente 1 linea cambiada, y el test
la descuenta de forma explicita en vez de aflojar el umbral.
"""
import os, json, re
from collections import Counter

R  = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(R)
B  = os.path.join(R, "pasada129_bloques")

def leer(p):   return open(p, encoding="utf-8").read()
def bloque(n): return leer(os.path.join(B, n))

informe = {"anclas": {}, "integridad": {}, "correccion_en_sitio": {}, "errores": []}

def integridad(ruta, antes, despues, perdidas_esperadas=0):
    ca, cd = Counter(antes.splitlines()), Counter(despues.splitlines())
    perdidas = {l: ca[l] - cd[l] for l in ca if cd[l] < ca[l]}
    n = sum(perdidas.values())
    informe["integridad"][ruta] = {
        "lineas_antes": len(antes.splitlines()),
        "lineas_despues": len(despues.splitlines()),
        "lineas_PERDIDAS": n,
        "perdidas_ESPERADAS": perdidas_esperadas,
        "ejemplos": [l[:90] for l in list(perdidas)[:3]]}
    if n != perdidas_esperadas:
        informe["errores"].append("%s: %d lineas perdidas, esperadas %d"
                                  % (ruta, n, perdidas_esperadas))
    return n

# ------------------------------------------- CORRECCION EN SITIO (129-P1)
MK = os.path.join(KB, "intel/market.md")
VIEJO = ("**CC-BY (Creative Commons), 7.048 B**, `sha12 a2010f343487` — "
         "**NO es MIT y el instrumento lo dejó SOLO**")
NUEVO = ("⛔ ~~**CC-BY (Creative Commons)**~~ → **CC0-1.0**, **7.048 B**, "
         "`sha12 a2010f343487` — **corregido en la pasada 129 (`129-P1`): esos bytes con esa "
         "huella SON el texto canónico del CC0 de SPDX, leído de los 16 cuerpos cacheados**")
s = leer(MK)
n_ocur = s.count(VIEJO)
informe["correccion_en_sitio"] = {"fichero": "intel/market.md",
                                  "ocurrencias_halladas": n_ocur}
if n_ocur != 1:
    informe["errores"].append("correccion en sitio: %d ocurrencias (debe ser 1)" % n_ocur)
else:
    open(MK, "w", encoding="utf-8").write(s.replace(VIEJO, NUEVO, 1))
    print("CORRIGE intel/market.md: 1 celda CC-BY -> CC0-1.0 (129-P1)")

# ---------------------------------------------------------------- EOF (5)
EOF = [("agents/top.md", "agents_top.md"),
       ("repos/foundations.md", "repos_foundations.md"),
       ("verticals/solutions.md", "verticals_solutions.md"),
       ("compose/patterns.md", "patterns.md"),
       ("intel/trends.md", "trends.md")]
for ruta, blq in EOF:
    p = os.path.join(KB, ruta)
    antes = leer(p)
    nuevo = antes + ("" if antes.endswith("\n") else "\n") + bloque(blq)
    open(p, "w", encoding="utf-8").write(nuevo)
    print("EOF    %-26s +%d lineas  perdidas=%d"
          % (ruta, len(nuevo.splitlines())-len(antes.splitlines()),
             integridad(ruta, antes, nuevo)))

# ------------------------------------------------- PREPEND (2 trending)
for ruta, blq in [("agents/trending.md", "agents_trending.md"),
                  ("repos/trending.md", "repos_trending.md")]:
    p = os.path.join(KB, ruta)
    antes = leer(p); lin = antes.splitlines(keepends=True)
    idx = next((i for i, l in enumerate(lin) if l.startswith("## 2026-")), None)
    if idx is None:
        informe["errores"].append("%s: no se halla ancla '## 2026-'" % ruta); continue
    informe["anclas"][ruta] = idx + 1
    nuevo = "".join(lin[:idx]) + bloque(blq) + "\n\n" + "".join(lin[idx:])
    open(p, "w", encoding="utf-8").write(nuevo)
    print("PRE    %-26s ancla linea %-5d +%d lineas  perdidas=%d"
          % (ruta, idx + 1, len(nuevo.splitlines())-len(antes.splitlines()),
             integridad(ruta, antes, nuevo)))

# ---------------------------------------------- market.md: 4 regiones + EOF
antes = leer(MK); lin = antes.splitlines(keepends=True)
ancla_opp = next((i for i, l in enumerate(lin)
                  if l.rstrip() == "## Opportunities by region"), None)
n_global = sum(1 for l in lin if l.startswith("### Global"))
informe["anclas"]["market:## Opportunities by region"] = (ancla_opp or -1) + 1
informe["anclas"]["market:### Global (debe ser 0)"] = n_global
if ancla_opp is None: informe["errores"].append("market.md: falta '## Opportunities by region'")
if n_global:          informe["errores"].append("market.md: ha aparecido '### Global'")

REG = [("North America", "market_North_America.md"), ("EMEA", "market_EMEA.md"),
       ("APAC", "market_APAC.md"), ("LATAM", "market_LATAM.md")]
pos = []
for nombre, blq in REG:
    i = next((j for j, l in enumerate(lin) if l.rstrip() == "### " + nombre), None)
    if i is None:
        informe["errores"].append("market.md: falta '### %s'" % nombre); continue
    informe["anclas"]["market:### " + nombre] = i + 1
    pos.append((i, nombre, blq))
    print("MARKET ancla ### %-15s linea %d" % (nombre, i + 1))

if len(pos) == 4 and not informe["errores"]:
    for i, nombre, blq in sorted(pos, reverse=True):      # DE ABAJO ARRIBA
        lin = lin[:i+1] + [bloque(blq) + "\n"] + lin[i+1:]
    nuevo = "".join(lin)
    nuevo = nuevo + ("" if nuevo.endswith("\n") else "\n") + bloque("market_eof.md")
    open(MK, "w", encoding="utf-8").write(nuevo)
    print("MARKET %-26s +%d lineas  perdidas=%d"
          % ("intel/market.md", len(nuevo.splitlines())-len(antes.splitlines()),
             integridad("intel/market.md", antes, nuevo)))
else:
    informe["errores"].append("market.md: NO se escribe, anclas incompletas")

# ------------------------------------------------------------ frontmatter
for ruta in ["agents/top.md","agents/trending.md","repos/foundations.md",
             "repos/trending.md","verticals/solutions.md","intel/market.md",
             "intel/trends.md","compose/patterns.md"]:
    p = os.path.join(KB, ruta); s = leer(p)
    s2 = re.sub(r'^(---\nindustry: travel\nregion: [^\n]+\nupdated: )[0-9-]+',
                r'\g<1>2026-12-30', s, count=1)
    if s2 != s: open(p, "w", encoding="utf-8").write(s2)

print()
print("ERRORES: %d" % len(informe["errores"]))
for e in informe["errores"]: print("   🔴", e)
tot = sum(v["lineas_PERDIDAS"] for v in informe["integridad"].values())
esp = sum(v["perdidas_ESPERADAS"] for v in informe["integridad"].values())
print("LINEAS PERDIDAS: %d   (esperadas por la correccion en sitio: %d)" % (tot, esp))
print("LINEAS AÑADIDAS: %d" % sum(v["lineas_despues"]-v["lineas_antes"]
                                  for v in informe["integridad"].values()))
json.dump(informe, open(os.path.join(R, "pasada129_insercion.json"), "w",
                        encoding="utf-8"), indent=1, ensure_ascii=False)
