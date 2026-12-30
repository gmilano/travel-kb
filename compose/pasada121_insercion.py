#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion de la pasada 121 (travel). CERO RED.

Convenciones MEDIDAS para `travel` (no copiadas de otra industria; se re-miden aqui):
  - agents/top.md, repos/foundations.md, verticals/solutions.md, compose/patterns.md,
    intel/trends.md  -> APPEND AL FINAL (EOF).
  - agents/trending.md, repos/trending.md -> PREPEND de una seccion fechada en la linea
    de la PRIMERA cabecera `## YYYY-MM-DD` (MEDIDA, no heredada), APPEND-ONLY.
  - intel/market.md -> un bloque `#### Anadido pasada 121` INSERTADO tras cada cabecera
    `### <Region>` (las CUATRO, vocabulario CERRADO), mas un bloque al EOF.
  - frontmatter `updated:` al dia en los ocho.

120-D5: PRE-VUELO. Se comprueba que los 12 bloques existen ANTES de escribir el primer
byte: un script de insercion no es atomico y la unica atomicidad barata es validar las
ENTRADAS antes de tocar las SALIDAS.
121: el puntero regional se MIDE TRAS el append y se sustituye en el marcador
`@@PUNTERO@@`, en vez de escribirse a mano (que es como se desfasa).
"""
import os, re, json, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BL = "/tmp/claude-0/-home-user-globant-kb/6defced1-064c-5845-8bfa-324789cf8423/scratchpad/b121"
FECHA = "2026-12-30"
REGIONES = ("North America", "EMEA", "APAC", "LATAM")   # vocabulario CERRADO

def leer(p):  return open(p, encoding='utf-8').read()
def escribir(p, s): open(p, 'w', encoding='utf-8').write(s)
def bl(n):    return leer(os.path.join(BL, n))

log = {"CERO_RED": True, "pasada": 121, "fecha": FECHA, "acciones": []}

BLOQUES = ["agents_top.md", "repos_foundations.md", "verticals_solutions.md",
           "compose_patterns.md", "intel_trends.md", "agents_trending.md",
           "repos_trending.md", "mkt_NA.md", "mkt_EMEA.md", "mkt_APAC.md",
           "mkt_LATAM.md", "mkt_EOF.md"]
faltan = [b for b in BLOQUES if not os.path.isfile(os.path.join(BL, b))]
vacios = [b for b in BLOQUES if b not in faltan
          and len(leer(os.path.join(BL, b)).strip()) < 40]
if faltan or vacios:
    print(json.dumps({"ABORTADO_EN_PRE_VUELO": {"faltan": faltan, "vacios": vacios},
                      "escrito": "NADA"}, ensure_ascii=False, indent=1)); sys.exit(1)
# el marcador del puntero debe existir EXACTAMENTE una vez
if bl("mkt_EOF.md").count("@@PUNTERO@@") != 1:
    print(json.dumps({"ABORTADO_EN_PRE_VUELO": "marcador @@PUNTERO@@ no aparece 1 vez",
                      "escrito": "NADA"}, ensure_ascii=False, indent=1)); sys.exit(1)
log["PRE_VUELO"] = {"bloques_exigidos": len(BLOQUES), "faltan": 0, "vacios": 0,
                    "marcador_puntero": "1 ocurrencia"}

# ---------- 1. APPEND al EOF ----------
APPEND = {"agents/top.md": "agents_top.md",
          "repos/foundations.md": "repos_foundations.md",
          "verticals/solutions.md": "verticals_solutions.md",
          "compose/patterns.md": "compose_patterns.md",
          "intel/trends.md": "intel_trends.md"}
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
           "repos/trending.md": "repos_trending.md"}
for dest, src in PREPEND.items():
    p = os.path.join(RAIZ, dest)
    antes = leer(p); lineas = antes.splitlines(keepends=True)
    n = primera_cab_fechada(antes)
    assert n, dest
    bloque = bl(src)
    if not bloque.endswith('\n\n'): bloque = bloque.rstrip('\n') + '\n\n'
    escribir(p, ''.join(lineas[:n-1]) + bloque + ''.join(lineas[n-1:]))
    log["acciones"].append({"fichero": dest, "modo": "PREPEND",
                            "linea_de_insercion_MEDIDA": n,
                            "lineas_antes": len(lineas),
                            "lineas_anadidas": len(bloque.splitlines())})

# ---------- 3. intel/market.md: 4 inserciones regionales + EOF ----------
p = os.path.join(RAIZ, "intel/market.md")
antes = leer(p); lineas = antes.splitlines(keepends=True)
pos = {}
for i, l in enumerate(lineas):                      # 116-D9: anclado a LINEA
    for r in REGIONES:
        if re.match(r'^### ' + re.escape(r) + r'\s*$', l.rstrip('\n')):
            assert r not in pos, "cabecera %s duplicada" % r
            pos[r] = i
assert set(pos) == set(REGIONES), pos
salida = list(lineas); anadidas = {}
MAPA = {"North America": "mkt_NA.md", "EMEA": "mkt_EMEA.md",
        "APAC": "mkt_APAC.md", "LATAM": "mkt_LATAM.md"}
for r in sorted(REGIONES, key=lambda x: -pos[x]):   # de ABAJO ARRIBA
    bloque = bl(MAPA[r])
    if not bloque.endswith('\n\n'): bloque = bloque.rstrip('\n') + '\n\n'
    salida[pos[r]+1:pos[r]+1] = [bloque]
    anadidas[r] = len(bloque.splitlines())
escribir(p, ''.join(salida).rstrip('\n') + '\n' + bl("mkt_EOF.md"))
log["acciones"].append({"fichero": "intel/market.md",
                        "modo": "4_INSERCIONES_REGIONALES_mas_EOF",
                        "cabeceras_halladas_ancladas_a_linea": {r: pos[r]+1 for r in REGIONES},
                        "lineas_anadidas_por_region": anadidas,
                        "lineas_anadidas_EOF": len(bl("mkt_EOF.md").splitlines())})

# ---------- 4. frontmatter `updated:` en los ocho ----------
OCHO = list(APPEND) + list(PREPEND) + ["intel/market.md"]
for dest in OCHO:
    q = os.path.join(RAIZ, dest); s = leer(q)
    s2, n = re.subn(r'^(---\nindustry: travel\nregion: [A-Za-z ]+\nupdated: )\d{4}-\d{2}-\d{2}',
                    r'\g<1>' + FECHA, s, count=1, flags=re.M)
    assert n == 1, "frontmatter no casado en %s" % dest
    escribir(q, s2)
log["frontmatter_actualizado_en"] = len(OCHO)

# ---------- 5. puntero regional MEDIDO tras el append y SUSTITUIDO ----------
def puntero(txt):
    out = {}
    for i, l in enumerate(txt.splitlines(), 1):
        for r in REGIONES:
            if re.match(r'^### ' + re.escape(r) + r'\s*$', l): out[r] = i
        if re.match(r'^## Posicionamiento Globant', l): out["Posicionamiento Globant"] = i
    return out
mkt = leer(os.path.join(RAIZ, "intel/market.md"))
P122 = puntero(mkt)
orden = list(REGIONES) + ["Posicionamiento Globant"]
assert all(k in P122 for k in orden), P122
texto_puntero = " · ".join("**%d**" % P122[k] for k in orden)
mkt2 = mkt.replace("@@PUNTERO@@", texto_puntero)
assert "@@PUNTERO@@" not in mkt2
escribir(os.path.join(RAIZ, "intel/market.md"), mkt2)
log["PUNTERO_PARA_LA_122"] = P122
log["puntero_sustituido"] = texto_puntero
log["control_116_D9_subcadena_###_EMEA"] = len(re.findall(r'### EMEA', mkt2))
log["cabeceras_###_EMEA_ancladas_a_linea"] = len([1 for l in mkt2.splitlines()
                                                  if re.match(r'^### EMEA\s*$', l)])
log["lineas_por_fichero_TRAS_el_append"] = {
    f: len(leer(os.path.join(RAIZ, f)).splitlines()) for f in OCHO}
print(json.dumps(log, ensure_ascii=False, indent=1))
