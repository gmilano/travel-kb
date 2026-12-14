#!/usr/bin/env python3
"""Puerta de la pasada 65: placeholders, estructura de tablas, frontmatter, newline.
Los controles se afirman ANTES de escanear el corpus (obligacion heredada)."""
import os, re, sys, glob

VOCAB = {"nombre","repo","repositorio","licencia","descripcion","descripción","agente",
         "tbd","todo","xxx","foo","bar","lorem","placeholder","ejemplo","example",
         "your-org","yourname","owner/repo","user/repo"}

def celdas(linea):
    s = linea.strip()
    if not (s.startswith("|") and s.endswith("|")):
        return None
    return [c.strip() for c in s[1:-1].split("|")]

def es_separador(cs):
    return cs is not None and all(re.fullmatch(r":?-{2,}:?", c) for c in cs if c)

def analizar(texto):
    """Devuelve (placeholders_reales, tablas, filas_datos, defectos_estructura)."""
    ph, tablas, filas, defectos = [], 0, 0, []
    lineas = texto.split("\n")
    dentro_fence = False
    i = 0
    while i < len(lineas):
        l = lineas[i]
        if l.lstrip().startswith("```"):
            dentro_fence = not dentro_fence
            i += 1; continue
        if dentro_fence:                       # nunca se juzga codigo
            i += 1; continue
        cs = celdas(l)
        if cs and i + 1 < len(lineas) and es_separador(celdas(lineas[i + 1])):
            cab = cs                            # ESTA es la fila de cabecera: inmune
            tablas += 1
            j, ndatos = i + 2, 0
            while j < len(lineas):
                cj = celdas(lineas[j])
                if cj is None or es_separador(cj):
                    break
                ndatos += 1; filas += 1
                if all(c == "" for c in cj):
                    defectos.append(("fila vacia", j + 1))
                limpias = [re.sub(r"[*`_~\[\]()]", "", c).strip().lower() for c in cj]
                cab_limpia = [re.sub(r"[*`_~\[\]()]", "", c).strip().lower() for c in cab]
                golpes = [k for k, c in enumerate(limpias) if c in VOCAB and c != ""]
                # 1) la fila REPITE su cabecera entera -> placeholder
                if limpias == cab_limpia:
                    ph.append((j + 1, 0, cj[0]))
                # 2) golpe en columna > 0 -> placeholder
                elif any(k > 0 for k in golpes):
                    k = next(k for k in golpes if k > 0)
                    ph.append((j + 1, k, cj[k]))
                # 3) golpe SOLO en columna 0: es una ETIQUETA de tabla transpuesta
                #    (Autor / Archivos / Licencia por filas) salvo que el resto de la
                #    fila tambien sea vocabulario o este vacio
                elif golpes == [0] and any(c == "" for c in limpias[1:]):
                    ph.append((j + 1, 0, cj[0]))
                j += 1
            if ndatos == 0:
                defectos.append(("tabla sin filas de datos", i + 1))
            i = j; continue
        i += 1
    return ph, tablas, filas, defectos

# ---------- CONTROLES, ANTES del corpus ----------
POS = ["| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| Nombre | Repo | Licencia |\n",
       "| Agente | Repo |\n| --- | --- |\n| TODO | foo |\n",
       "| A | B |\n| --- | --- |\n| ejemplo | bar |\n",
       "| A | B |\n| --- | --- |\n| x | your-org |\n",
       "| A | B |\n| --- | --- |\n|  |  |\n"]
NEG = ["| Nombre | Repo | Licencia |\n| --- | --- | --- |\n| TREK | liketrek/TREK | AGPL-3.0 |\n",
       "| API | Peldano |\n| --- | --- |\n| HotelSearch_v3 | swagger 2.0 |\n",
       "```\n| Nombre | Repo |\n| --- | --- |\n| Nombre | Repo |\n```\n",
       "| Region | Emisores |\n| --- | --- |\n| LATAM | 0 |\n",
       # tabla TRANSPUESTA: la columna 0 son ETIQUETAS, no datos (defecto hallado en la 65)
       "| Propiedad | Valor |\n| --- | --- |\n| Licencia | EUPL |\n",
       "| Magnitud | Valor |\n| --- | --- |\n| Repo | amadeus4dev/amadeus-python |\n",
       "| Campo | Contenido |\n| --- | --- |\n| Nombre | Amadeus IT Group SA |\n"]
fallos = []
for n, t in enumerate(POS):
    ph, _, _, d = analizar(t)
    if not (ph or d):
        fallos.append(f"CONTROL POSITIVO {n+1} NO DETECTADO")
for n, t in enumerate(NEG):
    ph, _, _, d = analizar(t)
    if ph or d:
        fallos.append(f"CONTROL NEGATIVO {n+1} MAL MARCADO: {ph} {d}")
if fallos:
    print("\n".join(fallos)); sys.exit(1)
print(f"CONTROLES: {len(POS)}/{len(POS)} positivos y {len(NEG)}/{len(NEG)} negativos AFIRMADOS antes del corpus\n")

# ---------- CORPUS ----------
REPO = "/tmp/travel-kb"
tot_ph = tot_tab = tot_fil = 0
defectos_todos = []
sin_fm, mal_region, sin_nl = [], [], []
VALID = {"North America", "EMEA", "APAC", "LATAM", "Global"}
ficheros = sorted(glob.glob(REPO + "/**/*.md", recursive=True))
for f in ficheros:
    raw = open(f, "rb").read()
    texto = raw.decode("utf-8")
    rel = os.path.relpath(f, REPO)
    if not raw.endswith(b"\n"):
        sin_nl.append(rel)
    if texto.startswith("---\n"):
        fm = texto.split("---\n")[1]
        m = re.search(r"^region:\s*(.+)$", fm, re.M)
        if m:
            for r in [x.strip() for x in m.group(1).split("|")]:
                if r not in VALID:
                    mal_region.append((rel, r))
        else:
            mal_region.append((rel, "SIN CAMPO region"))
    else:
        sin_fm.append(rel)
    ph, tab, fil, d = analizar(texto)
    tot_ph += len(ph); tot_tab += tab; tot_fil += fil
    for kind, ln in d:
        defectos_todos.append((rel, kind, ln))
    for ln, col, c in ph:
        print(f"  [PLACEHOLDER] {rel}:{ln} col{col} = {c!r}")

print(f"FICHEROS .md: {len(ficheros)}")
print(f"FRONTMATTER: {len(ficheros)-len(sin_fm)}/{len(ficheros)}  (sin: {sin_fm})")
print(f"REGION fuera del vocabulario cerrado: {len(mal_region)}  {mal_region}")
print(f"NEWLINE FINAL: {len(ficheros)-len(sin_nl)}/{len(ficheros)}  (sin: {sin_nl})")
print(f"TABLAS: {tot_tab}   FILAS DE DATOS: {tot_fil}")
print(f"DEFECTOS DE ESTRUCTURA: {len(defectos_todos)}  {defectos_todos[:6]}")
print(f"PLACEHOLDERS REALES: {tot_ph}")
