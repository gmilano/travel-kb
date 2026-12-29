#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion de la pasada 118 (travel). CERO RED. Se ejecuta con `python3 -I`.

CONVENCIONES DE ESTE REPOSITORIO, MEDIDAS EN LA 118 Y NO COPIADAS DE OTRA INDUSTRIA:
  * idioma ESPAÑOL; unidad `pasada NN`.
  * `agents/trending.md` y `repos/trending.md` PREPEND de una seccion fechada
    `## YYYY-MM-DD — pasada NN: ...`, en la linea de la PRIMERA cabecera fechada
    (medida: 17 y 16 respectivamente; NO se supone, se busca con regex).
  * `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`,
    `compose/patterns.md`, `intel/trends.md` APPEND al final.
  * `intel/market.md`: un bloque `#### Añadido pasada NN (fecha) — titular` JUSTO DEBAJO de
    cada `### REGION` (4 regiones, CERO `### Global`), y al final del fichero el addendum de
    tamaño de mercado, la lectura cruzada, la higiene y el PUNTERO para la pasada siguiente.
  * `compose/patterns.md` numera `## Patrón NNN` en serie GLOBAL (212 -> 213) y
    `## Receta P{NN}-{n}` por pasada.

115-D8 / 116-D9: todo recuento posterior al append se hace RELEYENDO el fichero y con
  regex ANCLADA A LINEA, nunca con subcadena ni de palabra.
115-D7: el puntero se compara contra `git show HEAD:intel/market.md`, no contra el fichero
  a medio escribir.
"""
import json, os, re, subprocess, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAG = sys.argv[1]
def leer(n): return open(os.path.join(FRAG, n), encoding="utf-8").read()
def ruta(f): return os.path.join(RAIZ, f)
def contenido(f): return open(ruta(f), encoding="utf-8").read()
def escribir(f, t): open(ruta(f), "w", encoding="utf-8").write(t)

audit = {"antes": {}, "despues": {}, "delta": {}}
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
            "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
for f in FICHEROS:
    audit["antes"][f] = len(contenido(f).split("\n"))

# ---------- 1. los dos trending: PREPEND en la primera cabecera fechada ----------
prepend_audit = {}
for f, frag in (("agents/trending.md", "agents_trending.md"),
                ("repos/trending.md", "repos_trending.md")):
    lineas = contenido(f).split("\n")
    idx = next((i for i, l in enumerate(lineas) if re.match(r'^## \d{4}-\d{2}-\d{2}', l)), None)
    assert idx is not None, f"{f}: no se localizo la primera cabecera fechada"
    nuevo = leer(frag).rstrip("\n").split("\n")
    lineas[idx:idx] = nuevo + [""]
    escribir(f, "\n".join(lineas))
    prepend_audit[f] = {"insertado_en_la_linea": idx + 1, "lineas_insertadas": len(nuevo) + 1}

# ---------- 2. los cinco APPEND al final ----------
append_audit = {}
for f, frag in (("agents/top.md", "agents_top.md"),
                ("repos/foundations.md", "repos_foundations.md"),
                ("verticals/solutions.md", "verticals.md"),
                ("compose/patterns.md", "patterns.md"),
                ("intel/trends.md", "trends.md")):
    t = contenido(f).rstrip("\n") + "\n" + leer(frag).rstrip("\n") + "\n"
    escribir(f, t)
    append_audit[f] = len(leer(frag).rstrip("\n").split("\n"))

# ---------- 3. intel/market.md: 4 bloques regionales + cola ----------
REG = {"North America": "market_NA.md", "EMEA": "market_EMEA.md",
       "APAC": "market_APAC.md", "LATAM": "market_LATAM.md"}
lineas = contenido("intel/market.md").split("\n")
# se insertan de ABAJO ARRIBA para que los indices de las de arriba no se muevan
posiciones = {}
for r in REG:
    hits = [i for i, l in enumerate(lineas) if re.match(r'^### ' + re.escape(r) + r'\s*$', l)]
    assert len(hits) == 1, f"market.md: `### {r}` anclado a linea aparece {len(hits)} veces"
    posiciones[r] = hits[0]
for r in sorted(posiciones, key=lambda x: -posiciones[x]):
    frag = leer(REG[r]).rstrip("\n").split("\n")
    i = posiciones[r] + 1
    lineas[i:i] = frag + [""]
escribir("intel/market.md", "\n".join(lineas))
# la cola, con el PUNTERO medido DESPUES de todo el append
t = contenido("intel/market.md").rstrip("\n") + "\n" + leer("market_eof.md").rstrip("\n") + "\n"
escribir("intel/market.md", t)

def puntero(txt):
    out = {}
    for i, l in enumerate(txt.split("\n"), 1):
        for r in ("North America", "EMEA", "APAC", "LATAM"):
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out
P = puntero(contenido("intel/market.md"))
linea_puntero = ("**{North America}** · **{EMEA}** · **{APAC}** · **{LATAM}** · "
                 "**{Posicionamiento Globant}**").format(**P)
escribir("intel/market.md", contenido("intel/market.md").rstrip("\n") + "\n" + linea_puntero + "\n")

# ---------- 4. VERIFICACION, releyendo (115-D8) con regex ANCLADA A LINEA ----------
mkt = contenido("intel/market.md")
def anclado(pat, txt): return len(re.findall(pat, txt, re.M))
verif_market = {
 "## Opportunities by region (anclado)": anclado(r'^## Opportunities by region\s*$', mkt),
 "### North America": anclado(r'^### North America\s*$', mkt),
 "### EMEA": anclado(r'^### EMEA\s*$', mkt),
 "### APAC": anclado(r'^### APAC\s*$', mkt),
 "### LATAM": anclado(r'^### LATAM\s*$', mkt),
 "### Global (debe ser 0)": anclado(r'^### Global\s*$', mkt),
 "#### Añadido pasada 118 (debe ser 4)": anclado(r'^#### Añadido pasada 118 ', mkt),
 "116_D9_la_SUBCADENA_### EMEA_cuenta": len(re.findall(r'### EMEA', mkt)),
 "PUNTERO_PARA_LA_119": P,
}
# cada bloque de la 118, bajo su propia region (no en otra) -- 115-D8
orden = sorted(((i, l) for i, l in enumerate(mkt.split("\n"), 1)
                if re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
                or re.match(r'^#### Añadido pasada 118 ', l)))
bajo_su_region, actual = {}, None
for i, l in orden:
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
    if m: actual = m.group(1)
    else: bajo_su_region.setdefault(actual, 0); bajo_su_region[actual] += 1
verif_market["bloques_118_por_region"] = bajo_su_region

for f in FICHEROS:
    audit["despues"][f] = len(contenido(f).split("\n"))
    audit["delta"][f] = audit["despues"][f] - audit["antes"][f]

# ---------- 5. la serie de ruido queda publicada UNA vez, en agents/trending.md ----------
tr = contenido("agents/trending.md")
ruido = {
 "id_publicado": 58,
 "apariciones_de_la_etiqueta_en_agents_trending": len(re.findall(r'Serie de ruido\s+#58', tr)),
 "apariciones_en_los_otros_siete": sum(len(re.findall(r'Serie de ruido\s+#58', contenido(f)))
                                       for f in FICHEROS if f != "agents/trending.md"),
 "declarado": "desde la pasada 115 la serie es un IDENTIFICADOR SIN MEDICION: no se corrio aguja alguna",
}

out = {"CERO_RED": True, "prepend": prepend_audit, "append_lineas": append_audit,
       "market": verif_market, "lineas": audit, "serie_de_ruido": ruido,
       "CERO_BORRADOS": all(v >= 0 for v in audit["delta"].values())}
print(json.dumps(out, ensure_ascii=False, indent=1))
