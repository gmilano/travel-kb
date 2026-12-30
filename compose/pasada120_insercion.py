#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion de la pasada 120 (travel). CERO RED.

Convenciones MEDIDAS para `travel` (no copiadas de otra industria):
  - agents/top.md, repos/foundations.md, verticals/solutions.md, compose/patterns.md,
    intel/trends.md  -> APPEND AL FINAL (EOF).
  - agents/trending.md, repos/trending.md -> PREPEND de una seccion fechada en la linea
    de la PRIMERA cabecera `## YYYY-MM-DD` (medida: 17 y 16), APPEND-ONLY, la historia
    queda debajo.
  - intel/market.md -> un bloque `#### Anadido pasada NNN` INSERTADO justo despues de
    cada cabecera `### <Region>` (las cuatro, vocabulario CERRADO), mas un bloque al EOF.
  - frontmatter `updated:` se pone al dia en los ocho.

118-D5: esta medida NO hereda de la pasada anterior si un fichero es append-only;
        lo decide el flujo de ESTA pasada, y aqui esta declarado arriba.
"""
import os, re, json, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BL   = "/tmp/claude-0/-home-user-globant-kb/0bb46187-da65-58cd-b0eb-f5215d4cb2e4/scratchpad/b"
FECHA = "2026-12-30"
REGIONES = ("North America", "EMEA", "APAC", "LATAM")   # vocabulario CERRADO

def leer(p):  return open(p, encoding='utf-8').read()
def escribir(p, s): open(p, 'w', encoding='utf-8').write(s)
def bl(n):    return leer(os.path.join(BL, n))

log = {"CERO_RED": True, "pasada": 120, "fecha": FECHA, "acciones": []}

# ---------- 0. PRE-VUELO (120-D5): se comprueba que TODOS los bloques existen ANTES de
# escribir el primer byte. La primera corrida de este instrumento escribio 7 de 8 ficheros
# y murio en el octavo por un nombre de fichero mal mapeado, dejando el repositorio con
# contenido nuevo y frontmatter viejo. Un script de insercion NO es atomico: la unica
# atomicidad barata es validar las ENTRADAS antes de tocar las SALIDAS.
BLOQUES = ["agents_top.md", "repos_foundations.md", "verticals_solutions.md",
           "compose_patterns.md", "intel_trends.md", "agents_trending.md",
           "repos_trending.md", "mkt_NA.md", "mkt_EMEA.md", "mkt_APAC.md",
           "mkt_LATAM.md", "mkt_EOF.md"]
faltan = [b for b in BLOQUES if not os.path.isfile(os.path.join(BL, b))]
if faltan:
    print(json.dumps({"ABORTADO_EN_PRE_VUELO": faltan, "escrito": "NADA"},
                     ensure_ascii=False, indent=1)); sys.exit(1)
log["PRE_VUELO"] = {"bloques_exigidos": len(BLOQUES), "faltan": 0}

# ---------- 1. APPEND al EOF ----------
APPEND = {
  "agents/top.md":          "agents_top.md",
  "repos/foundations.md":   "repos_foundations.md",
  "verticals/solutions.md": "verticals_solutions.md",
  "compose/patterns.md":    "compose_patterns.md",
  "intel/trends.md":        "intel_trends.md",
}
for dest, src in APPEND.items():
    p = os.path.join(RAIZ, dest)
    antes = leer(p); bloque = bl(src)
    escribir(p, antes.rstrip('\n') + '\n' + bloque)
    log["acciones"].append({"fichero": dest, "modo": "APPEND_EOF",
                            "lineas_antes": len(antes.splitlines()),
                            "lineas_anadidas": len(bloque.splitlines())})

# ---------- 2. PREPEND en los dos trending ----------
def primera_cab_fechada(txt):
    for i, l in enumerate(txt.splitlines(), 1):
        if re.match(r'^## \d{4}-\d{2}-\d{2}', l): return i
    return None
PREPEND = {"agents/trending.md": "agents_trending.md",
           "repos/trending.md":  "repos_trending.md"}
for dest, src in PREPEND.items():
    p = os.path.join(RAIZ, dest)
    antes = leer(p); lineas = antes.splitlines(keepends=True)
    n = primera_cab_fechada(antes)
    assert n, dest
    bloque = bl(src)
    if not bloque.endswith('\n\n'): bloque = bloque.rstrip('\n') + '\n\n'
    nuevo = ''.join(lineas[:n-1]) + bloque + ''.join(lineas[n-1:])
    escribir(p, nuevo)
    log["acciones"].append({"fichero": dest, "modo": "PREPEND",
                            "linea_de_insercion_MEDIDA": n,
                            "lineas_antes": len(lineas),
                            "lineas_anadidas": len(bloque.splitlines())})

# ---------- 3. intel/market.md: 4 inserciones regionales + EOF ----------
p = os.path.join(RAIZ, "intel/market.md")
antes = leer(p); lineas = antes.splitlines(keepends=True)
# localizar las cuatro cabeceras ANCLADAS A LINEA (116-D9: la subcadena miente)
pos = {}
for i, l in enumerate(lineas):
    for r in REGIONES:
        if re.match(r'^### ' + re.escape(r) + r'\s*$', l.rstrip('\n')):
            assert r not in pos, "cabecera %s duplicada" % r
            pos[r] = i
assert set(pos) == set(REGIONES), pos
# insertar de ABAJO ARRIBA para no desplazar los indices aun no usados
salida = list(lineas)
anadidas = {}
for r in sorted(REGIONES, key=lambda x: -pos[x]):
    bloque = bl({"North America": "mkt_NA.md", "EMEA": "mkt_EMEA.md", "APAC": "mkt_APAC.md", "LATAM": "mkt_LATAM.md"}[r])
    if not bloque.endswith('\n\n'): bloque = bloque.rstrip('\n') + '\n\n'
    salida[pos[r]+1:pos[r]+1] = [bloque]
    anadidas[r] = len(bloque.splitlines())
texto = ''.join(salida).rstrip('\n') + '\n' + bl("mkt_EOF.md")
escribir(p, texto)
log["acciones"].append({"fichero": "intel/market.md", "modo": "4_INSERCIONES_REGIONALES_mas_EOF",
                        "cabeceras_halladas_ancladas_a_linea": {r: pos[r]+1 for r in REGIONES},
                        "lineas_anadidas_por_region": anadidas,
                        "lineas_anadidas_EOF": len(bl("mkt_EOF.md").splitlines())})

# ---------- 4. frontmatter `updated:` en los ocho ----------
OCHO = list(APPEND) + list(PREPEND) + ["intel/market.md"]
for dest in OCHO:
    p = os.path.join(RAIZ, dest)
    s = leer(p)
    s2, n = re.subn(r'^(---\nindustry: travel\nregion: [A-Za-z ]+\nupdated: )\d{4}-\d{2}-\d{2}',
                    r'\g<1>' + FECHA, s, count=1, flags=re.M)
    assert n == 1, "frontmatter no casado en %s" % dest
    escribir(p, s2)
log["frontmatter_actualizado_en"] = len(OCHO)

# ---------- 5. puntero regional NUEVO, medido TRAS el append ----------
mkt = leer(os.path.join(RAIZ, "intel/market.md"))
def puntero(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        for r in REGIONES:
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out
PUNTERO_121 = puntero(mkt)
log["PUNTERO_PARA_LA_121"] = PUNTERO_121
log["control_116_D9_subcadena_###_EMEA"] = len(re.findall(r'### EMEA', mkt))
log["cabeceras_###_EMEA_ancladas_a_linea"] = len([1 for l in mkt.splitlines()
                                                  if re.match(r'^### EMEA\s*$', l)])
log["lineas_por_fichero_TRAS_el_append"] = {
    f: len(leer(os.path.join(RAIZ, f)).splitlines()) for f in OCHO}
print(json.dumps(log, ensure_ascii=False, indent=1))
