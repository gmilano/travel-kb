#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de cierre — pasada 83 (travel). Se corre ANTES de confirmar nada.

Afirma en CODIGO lo que el resumen de la pasada va a afirmar en prosa:
frontmatter, vocabulario CERRADO de region, ausencia de filas de cabecera
publicadas como dato, integridad del sobre y forma del diffstat.
"""
import hashlib, re, subprocess, sys

FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md", "intel/market.md",
            "intel/trends.md", "compose/patterns.md"]
REGIONES = {"North America", "EMEA", "APAC", "LATAM", "Global"}
SOBRE = "compose/predictions_pasada83.md"
COPIA = ("/tmp/claude-0/-home-user-globant-kb/"
         "9c8b0364-37a9-5828-9c22-96d0e93694d3/scratchpad/sobre83_sellado.md")

ok = fail = 0
def chk(label, cond):
    global ok, fail
    if cond: ok += 1; print(f"  OK   {label}")
    else:    fail += 1; print(f"  FAIL {label}")

print("— frontmatter y vocabulario cerrado —")
for p in FICHEROS:
    t = open(p, encoding="utf-8").read()
    m = re.match(r"---\nindustry: (\S+)\nregion: ([^\n]+)\nupdated: (\d{4}-\d{2}-\d{2})\n---\n", t)
    chk(f"{p}: frontmatter bien formado", m is not None)
    if m:
        chk(f"{p}: industry=travel", m.group(1) == "travel")
        chk(f"{p}: region '{m.group(2)}' en vocabulario CERRADO", m.group(2) in REGIONES)
        chk(f"{p}: updated=2026-12-24", m.group(3) == "2026-12-24")

print("\n— filas de cabecera publicadas como dato (la trampa de la flota) —")
# 🔴 PRIMERA VERSION DE ESTE GATE: 4 FALSOS POSITIVOS. Marcaba toda fila que
# CONTUVIERA 'Nombre|Repo' o 'Ejemplo', sin mirar si era una CABECERA LEGITIMA
# (seguida de su fila separadora) ni si estaba dentro de un bloque de codigo.
# La trampa de la flota NO es que exista una cabecera: es que una cabecera o una
# fila de ejemplo se publique COMO DATO, es decir HUERFANA (sin separadora
# debajo) o con celdas de relleno. Corregido y BLOQUEADO con controles de
# regresion que exigen que una cabecera legitima salga SILENCIOSA.

def filas_huerfanas(texto):
    """Filas de tabla sospechosas que NO son cabecera legitima ni van en codigo."""
    out, en_codigo = [], False
    lineas = texto.splitlines()
    for i, l in enumerate(lineas):
        if l.lstrip().startswith("```"):
            en_codigo = not en_codigo; continue
        if en_codigo or not l.lstrip().startswith("|"):
            continue
        sig = lineas[i + 1] if i + 1 < len(lineas) else ""
        es_cabecera = bool(re.match(r"^\s*\|[\s:|-]+\|\s*$", sig))
        celdas = [c.strip() for c in l.strip().strip("|").split("|")]
        relleno = {"nombre", "repo", "licencia", "name", "license", "xxx",
                   "todo", "ejemplo", "example", "agente", "descripcion",
                   "descripción", "..."}
        # sospechosa: NO es cabecera legitima Y todas sus celdas son relleno
        if not es_cabecera and celdas and all(c.lower() in relleno for c in celdas):
            out.append((i + 1, l.strip()[:70]))
    return out

for p_ in FICHEROS:
    h = filas_huerfanas(open(p_, encoding="utf-8").read())
    chk(f"{p_}: sin filas de relleno huerfanas (halladas {len(h)})" +
        (f" -> {h[:2]}" if h else ""), not h)

# --- controles de REGRESION del propio gate (obligacion 6 / 82-L5) ----------
CAB_LEGITIMA = "| Nombre | Repo | Licencia |\n|---|---|---|\n| PetClearance | x | MIT |\n"
HUERFANA     = "texto\n| Nombre | Repo | Licencia |\ntexto\n"
EN_CODIGO    = "```\n| Nombre | Repo | Licencia |\n```\n"
chk("REGRESION: una cabecera LEGITIMA (con separadora) sale SILENCIOSA",
    filas_huerfanas(CAB_LEGITIMA) == [])
chk("REGRESION: una fila de relleno HUERFANA SI se caza",
    len(filas_huerfanas(HUERFANA)) == 1)
chk("REGRESION: una fila dentro de un bloque de codigo sale SILENCIOSA",
    filas_huerfanas(EN_CODIGO) == [])

print("\n— placeholders de repositorio inventado —")
# OWNER/REPO dentro de una PLANTILLA DE COMANDO es documentacion, no un dato.
for p_ in FICHEROS:
    malos = []
    en_codigo = False
    for i, l in enumerate(open(p_, encoding="utf-8").read().splitlines()):
        if l.lstrip().startswith("```"):
            en_codigo = not en_codigo; continue
        if re.search(r"github\.com/(usuario|user|owner|ejemplo|example)/", l, re.I):
            if not (en_codigo or re.search(r"\bgit (clone|ls-remote)\b|`", l)):
                malos.append((i + 1, l.strip()[:70]))
    chk(f"{p_}: sin repo-placeholder fuera de plantilla (hallados {len(malos)})" +
        (f" -> {malos[:2]}" if malos else ""), not malos)

print("\n— integridad del sobre (sellado antes de la primera busqueda) —")
a = open(SOBRE, "rb").read()
try:
    b = open(COPIA, "rb").read()
    chk(f"sobre identico a la copia guardada fuera del repo ({len(a)} B)", a == b)
except FileNotFoundError:
    chk("copia externa del sobre presente", False)
chk(f"sha256-12 del sobre == dc6a64929f56 (declarado al sellar)",
    hashlib.sha256(a).hexdigest()[:12] == "dc6a64929f56")
log = subprocess.run(["git", "log", "--oneline", "--", SOBRE],
                     capture_output=True, text=True).stdout.strip().splitlines()
chk(f"el sobre tiene EXACTAMENTE un commit (tiene {len(log)})", len(log) == 1)

print("\n— forma del diffstat —")
st = subprocess.run(["git", "diff", "--numstat", "HEAD"], capture_output=True, text=True).stdout
filas = [l.split("\t") for l in st.strip().splitlines() if l.strip()]
tocados = {f[2] for f in filas}
adds = sum(int(f[0]) for f in filas if f[0] != "-")
dels = sum(int(f[1]) for f in filas if f[1] != "-")
print(f"  ficheros tocados: {len(tocados)} · +{adds} / -{dels}")
chk("los 8 ficheros de contenido estan tocados", set(FICHEROS) <= tocados)
chk(f"las bajas son EXACTAMENTE 8 (la linea de fecha de cada frontmatter): {dels}", dels == 8)
chk("el sobre NO aparece en el diff del arbol de trabajo", SOBRE not in tocados)
chk(f"crecimiento sustancial (+{adds} > 400)", adds > 400)

print(f"\nVERDE {ok} · ROJO {fail}")
sys.exit(1 if fail else 0)
