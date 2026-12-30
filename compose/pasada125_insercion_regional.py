#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 125 (travel) -- inserta un bloque tras CADA UNA de las cuatro cabeceras
`### <Region>` de intel/market.md. VERIFICA las seis anclas ANTES de tocar nada y
ABORTA si alguna no coincide (convencion de la 124, 120-D6).
Vocabulario de region CERRADO: North America, EMEA, APAC, LATAM. NO hay `### Global`.
"""
import io, sys, os, json

KB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MD = os.path.join(KB, "intel", "market.md")
BL = "/tmp/claude-0/-home-user-globant-kb/e5ff1d8c-2d78-5f12-b67c-19604426a3a4/scratchpad/bloques"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
ESPERADO = {"## Opportunities by region": 560, "### North America": 562,
            "### EMEA": 4690, "### APAC": 9792, "### LATAM": 14378,
            "## Posicionamiento Globant": 19458}

lineas = io.open(MD, encoding="utf-8").read().split("\n")

# --- control: las seis anclas, una a una, ANTES de insertar ---
medido, fallos = {}, []
for anc, esp in ESPERADO.items():
    hits = [i + 1 for i, l in enumerate(lineas) if l.rstrip() == anc]
    medido[anc] = hits
    if len(hits) != 1:
        fallos.append("%s: %d ocurrencias %s" % (anc, len(hits), hits))
    elif hits[0] != esp:
        fallos.append("%s: esperada %d, medida %d" % (anc, esp, hits[0]))
# --- control NEGATIVO: `### Global` NO debe existir en este fichero ---
glob = [i + 1 for i, l in enumerate(lineas) if l.rstrip() == "### Global"]
if glob:
    fallos.append("### Global EXISTE en %s y no debe" % glob)

if fallos:
    print("ABORTADO, no se tocó nada:", file=sys.stderr)
    for f in fallos: print("  - " + f, file=sys.stderr)
    sys.exit(1)
print("✅ seis anclas verificadas, desfase 0: %s" % json.dumps({k: v[0] for k, v in medido.items()}))
print("✅ control negativo: `### Global` ausente")

# --- insertar de ABAJO ARRIBA para no mover las anclas que faltan ---
for reg in sorted(REGIONES, key=lambda r: ESPERADO["### " + r], reverse=True):
    bloque = io.open(os.path.join(BL, reg.replace(" ", "_") + ".md"), encoding="utf-8").read().rstrip("\n")
    i = ESPERADO["### " + reg] - 1              # indice 0 de la cabecera
    assert lineas[i].rstrip() == "### " + reg
    lineas[i + 1:i + 1] = ["", bloque, ""]
    print("   insertado tras `### %s` (linea %d), %d lineas" % (reg, i + 1, bloque.count("\n") + 1))

io.open(MD, "w", encoding="utf-8").write("\n".join(lineas))
print("escrito %s" % MD)
