#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de la pasada 104 (travel). Se corre ANTES del commit de contenido.

🔴 DOS DEFECTOS DE LA PRIMERA VERSION DE ESTA PUERTA, cazados por sus propios controles:

`104-D7` -- **COMPROBABA LAS URLs POR UN CANAL QUE DEVUELVE 403 A TODO.** `github.com/<slug>`
  dio **403 en 31 de 31**, incluidos `motis-project/motis` (que esta KB publica desde hace
  pasadas) y `Pennyw0rth/NetExec` (6.174 estrellas). **Un 403 UNIFORME es firma de CANAL,
  no de repositorio** -- y los dos repos conocidos funcionan aqui de CONTROL POSITIVO
  accidental. `retail` ya lo habia medido para `curl -sI`; se extiende a los GET de HTML.
  ⇒ La existencia se comprueba por los canales que SI funcionan: `raw.githubusercontent.com`
  y `gh api search/repositories`, que es ademas por donde se leyo cada licencia publicada.

`104-D8` -- **EL DETECTOR DE "CABECERA PUBLICADA COMO DATO" MARCABA CABECERAS DE TABLAS
  REALES.** `\\|\\s*Nombre\\s*\\|` casa la cabecera de CUALQUIER tabla legitima: dio 36
  positivos, **y uno de ellos es el CONTROL POSITIVO que esta misma KB escribio en
  `intel/trends.md:10200`.** 🔑 **Cuarta vez en esta KB que un chequeo no distingue COMETER
  de DENUNCIAR** (`99-D5`, `103-D2`, `104-D4`). ⇒ Una cabecera solo es defecto si NO la
  siguen un separador y al menos UNA fila de datos: eso es lo que se mide ahora.
"""
import re, os, sys, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES = {"North America","EMEA","APAC","LATAM","Global"}
fallos = []

print("=== 1. frontmatter y vocabulario CERRADO de region")
for f in CONT:
    t = open(f, encoding="utf-8").read()
    m = re.match(r'^---\nindustry: (\S+)\nregion: (.+)\nupdated: (\d{4}-\d{2}-\d{2})\n---\n', t)
    if not m: fallos.append(f"{f}: frontmatter ausente o mal formado"); continue
    ind, reg, upd = m.groups()
    if ind != "travel": fallos.append(f"{f}: industry={ind}")
    if reg.strip() not in REGIONES: fallos.append(f"{f}: region `{reg}` FUERA del vocabulario cerrado")
    if upd != "2026-12-29": fallos.append(f"{f}: updated={upd}")
    print(f"  ✅ {f}: industry={ind} region={reg} updated={upd}")

print("\n=== 2. CABECERA PUBLICADA COMO DATO (una cabecera sin filas debajo)")
CAB = re.compile(r'^\s*\|\s*(Nombre|Name|Pieza|Agente|Repo|Plataforma|Corpus)\s*\|', re.I)
SEP = re.compile(r'^\s*\|[\s:\-|]+\|\s*$')
FILA = re.compile(r'^\s*\|.+\|\s*$')
huerfanas = 0
for f in CONT:
    L = open(f, encoding="utf-8").read().split("\n")
    for i, l in enumerate(L):
        if not CAB.match(l): continue
        sep = L[i+1] if i+1 < len(L) else ""
        dato = L[i+2] if i+2 < len(L) else ""
        # 🔴 `104-D9`, mio: si NO hay separador debajo, la linea NO ES UNA CABECERA --
        # es una FILA de una tabla TRANSPUESTA (`| repo | <valor> |`). Marcarla era
        # confundir el objeto con su nombre. Solo es cabecera si la sigue un separador.
        if not SEP.match(sep):
            continue
        if not (FILA.match(dato) and not SEP.match(dato)):
            huerfanas += 1
            fallos.append(f"{f}:{i+1}: CABECERA SIN FILAS DE DATOS -> {l.strip()[:70]}")
print(f"  cabeceras de tabla inspeccionadas con su separador y su primera fila")
print(f"  {'✅ 0 cabeceras huerfanas' if huerfanas==0 else f'🔴 {huerfanas} huerfanas'}")

print("\n=== 3. marcadores de relleno de verdad (owner/repo genericos EN TABLA)")
GEN = re.compile(r'github\.com/(owner|usuario|user|org|OWNER|REPO)/', )
for f in CONT:
    for i, l in enumerate(open(f, encoding="utf-8"), 1):
        # 🔴 `104-D9` (2.ª mitad): `github.com/owner/repo` ENTRE COMILLAS INVERSAS es la
        # DESCRIPCION DE UN FORMATO ("slugs `github.com/owner/repo` distintos"), no un slug
        # de relleno. Se excluye lo que va en `code span`.
        sin_code = re.sub(r'`[^`]*`', '', l)
        if GEN.search(sin_code) and l.lstrip().startswith("|"):
            fallos.append(f"{f}:{i}: slug generico en tabla -> {l.strip()[:70]}")
print("  ✅ sin slugs genericos dentro de tablas" if not any("slug generico" in x for x in fallos) else "  🔴 hay")

print("\n=== 4. existencia por los canales QUE FUNCIONAN (raw + search), con CONTROLES")
NUEVAS = ["Et1enneee/tripscout-skill","HANKSEN/Hks-Travel-Skill","Leon-KTlan/travel-skill",
 "Aprillllllw/paper-roadbook","huanyuzhilv/skills-travel-planner","SquirrelSong5/travel-planner-skill",
 "tanweiping1012-source/travel-planner","mrsunjc/TravelPilot-agent-skills","XiaoiYuyao/travel-agent-skill",
 "harperreed/travel-agent","WinWin-travel/MCP-server","esakrissa/hotels_mcp_server",
 "apljacob/travel-agent","Y-66/Traveler","howl-anderson/ATIS_dataset","Maluuba/frames",
 "quankiquanki/skytrax-reviews-dataset","robotumbel/IndoHotelABSA",
 "qandos-git/AFRD-arabic-fake-reviews-dataset","salaamalykum/Chinese-Muslim-Travel",
 "DoubangoTelecom/tesseractMRZ","ellisp/Tcomp-r-package","Small-Voyage/turkey-travel-places",
 "jc-datarchitect/trip-u","CVxTz/travel_dataset","adsorgcn/hotel-corporate-codes",
 "cgarza880615/erp-agencia-viajes","fybersec/agencia-viajes-sqlserver","reulison/price_prediction"]
CTRL_POS = ["motis-project/motis"]                       # existe con certeza: 666★, publicado aqui
CTRL_NEG = ["gmilano/no-existe-este-repo-104", "Et1enneee/tripscout-skill-NO"]   # NO debe existir
def existe(slug):
    for rama in ("main","master"):
        for g in ("README.md","readme.md","LICENSE",".gitignore","package.json"):
            c = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","--max-time","15",
                 f"https://raw.githubusercontent.com/{slug}/{rama}/{g}"],
                 capture_output=True, text=True).stdout.strip()
            if c == "200": return True, f"raw {rama}/{g}"
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True)
    if r.returncode == 0 and '"full_name"' in r.stdout: return True, "search/repositories"
    return False, "ni raw ni search"
print(f"  CONTROL POSITIVO:")
for s in CTRL_POS:
    ok, via = existe(s); print(f"    {'✅' if ok else '🔴'} {s} -> {via}")
    if not ok: fallos.append(f"CONTROL POSITIVO fallo: {s} -- el canal no sirve, no se puede concluir nada")
print(f"  CONTROL NEGATIVO:")
for s in CTRL_NEG:
    ok, via = existe(s); print(f"    {'🔴' if ok else '✅'} {s} -> {'existe (MAL)' if ok else 'no existe, correcto'}")
    if ok: fallos.append(f"CONTROL NEGATIVO fallo: {s} dio existente")
print(f"  las {len(NUEVAS)} publicadas:")
malas = []
for s in NUEVAS:
    ok, via = existe(s)
    if not ok: malas.append(s); print(f"    🔴 {s} -> {via}")
if malas: fallos.append(f"no resuelven por ningun canal: {malas}")
else: print(f"    ✅ las {len(NUEVAS)} existen")

print("\n=== 5. numeracion continua")
pat = [int(x) for x in re.findall(r'^## Patrón (\d+)', open("compose/patterns.md",encoding="utf-8").read(), re.M)]
tre = [int(x) for x in re.findall(r'^## (\d+)\.', open("intel/trends.md",encoding="utf-8").read(), re.M)]
print(f"  Patrón max={max(pat)} (se espera 152) · tendencias max={max(tre)} (se espera 757)")
if max(pat) != 152: fallos.append(f"Patrón max={max(pat)}")
if max(tre) != 757: fallos.append(f"tendencias max={max(tre)}")

print("\n" + ("🔴 PUERTA CERRADA:\n   " + "\n   ".join(fallos) if fallos else "✅ PUERTA ABIERTA: 0 fallos"))
sys.exit(1 if fallos else 0)
