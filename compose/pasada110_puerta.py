#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 110 (travel). Se corre ANTES de commitear el contenido.
🔴 `108-D7`: una CABECERA markdown legitima DEBE decir `| Nombre | Repo | Licencia |`.
   Lo prohibido es una cabecera SIN su fila separadora.
🔴 `108-D9`: el detector dispara sobre PROSA y sobre plantillas de shell. Una fila de tabla
   EMPIEZA POR `|`. Y lleva CONTROL POSITIVO al lado (`89-D2`).
🔴 `108-D6`: `curl https://github.com/<slug>` es 403 UNIVERSAL. Nada de eso aqui.
"""
import os, re, sys, json, subprocess
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTENIDO = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
             "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES = {"North America","EMEA","APAC","LATAM","Global"}
fallos = []

print("=== (1) FRONTMATTER y vocabulario CERRADO de region")
for f in CONTENIDO:
    t = open(f, encoding="utf-8").read()
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m: fallos.append(f"{f}: SIN frontmatter"); print(f"  🔴 {f}: SIN frontmatter"); continue
    campos = dict(re.findall(r'^(\w+):\s*(.+)$', m.group(1), re.M))
    reg, ind, upd = campos.get("region"), campos.get("industry"), campos.get("updated")
    ok = reg in REGIONES and ind == "travel" and re.match(r'^\d{4}-\d{2}-\d{2}$', upd or "")
    if not ok: fallos.append(f"{f}: frontmatter invalido {campos}")
    print(f"  {'✅' if ok else '🔴'} {f:<24} industry={ind} region={reg} updated={upd}")

print("\n=== (2) FILAS PLANTILLA como dato (cabecera SIN separadora)")
RX_PLANTILLA = re.compile(r'^\|\s*(Nombre|Name|Repo|Licencia|License|Descripci[óo]n|TBD|XXX|'
                          r'OWNER/REPO|ejemplo|example)\s*\|', re.I)
n_sosp = 0
for f in CONTENIDO:
    lineas = open(f, encoding="utf-8").read().split("\n")
    for i, l in enumerate(lineas):
        if not l.strip().startswith("|"): continue        # `108-D9`: solo filas de tabla
        if not RX_PLANTILLA.match(l.strip()): continue
        # 🔴 `109-D8`: en una tabla TRANSPUESTA (`| campo | valor |`) el nombre del campo es la
        # ETIQUETA DE FILA, no una cabecera. Cinco filas legitimas acusadas con la regla anterior.
        # Una cabecera plantilla de verdad tiene VARIAS celdas de vocabulario de cabecera; una
        # fila transpuesta tiene UNA. Se exige >= 2. (`108-D7` una capa mas adentro.)
        celdas = [c.strip() for c in l.strip().strip("|").split("|")]
        n_cab = sum(1 for c in celdas if RX_PLANTILLA.match("| " + c + " |"))
        if n_cab < 2: continue
        sig = lineas[i+1].strip() if i+1 < len(lineas) else ""
        tiene_sep = bool(re.match(r'^\|[\s\-:|]+\|$', sig))
        if not tiene_sep:
            n_sosp += 1; fallos.append(f"{f}:{i+1} cabecera SIN separadora: {l.strip()[:70]}")
            print(f"  🔴 {f}:{i+1} {l.strip()[:70]}")
print(f"  {'✅' if not n_sosp else '🔴'} cabeceras sin separadora: {n_sosp}")
# CONTROL POSITIVO (`89-D2`): el detector DEBE disparar sobre un caso construido
ctrl = ["| Nombre | Repo | Licencia |", "no es fila de tabla | Nombre | Repo |"]
def n_cab_de(l):
    cs = [c.strip() for c in l.strip().strip("|").split("|")]
    return sum(1 for c in cs if RX_PLANTILLA.match("| " + c + " |"))
d1 = bool(RX_PLANTILLA.match(ctrl[0])) and n_cab_de(ctrl[0]) >= 2
d2 = ctrl[1].strip().startswith("|")
print(f"  {'✅' if n_cab_de(ctrl[0])==3 else '🔴'} CONTROL: `| Nombre | Repo | Licencia |` tiene "
      f"{n_cab_de(ctrl[0])} celdas de cabecera (>= 2 => plantilla)")
print(f"  {'✅' if n_cab_de('| Licencia | **ninguna** | **MIT** |')==1 else '🔴'} CONTROL: fila "
      f"TRANSPUESTA `| Licencia | **ninguna** | **MIT** |` tiene "
      f"{n_cab_de('| Licencia | **ninguna** | **MIT** |')} => NO es plantilla")
print(f"  {'✅' if d1 else '🔴'} CONTROL POSITIVO: el detector reconoce `{ctrl[0]}` -> {d1}")
print(f"  {'✅' if not d2 else '🔴'} CONTROL NEGATIVO: prosa con pipes NO es fila -> {not d2}")
if not d1: fallos.append("el detector de plantillas no dispara sobre su control positivo")

print("\n=== (3) APPEND-ONLY de los dos trending (`108-D8`: historia desde la seccion ANTERIOR)")
for f, anc in [("agents/trending.md", r'^## 2026-12-29 — pasada 108: 🥇'),
               ("repos/trending.md",  r'^## 2026-12-29 — pasada 108: \*\*seis agujas')]:
    vivo = open(f, encoding="utf-8").read()
    previo = subprocess.run(["git","show",f"HEAD:{f}"], capture_output=True, text=True).stdout
    m = re.search(anc, previo, re.M)
    hist = previo[m.start():]
    ok = hist in vivo
    idx110 = vivo.find("pasada 110"); idx109 = vivo.find("pasada 109: ")
    orden = 0 <= idx110 < idx109
    print(f"  {'✅' if ok else '🔴'} {f}: historia de la 109 a EOF INTACTA ({len(hist.split(chr(10)))} lineas)")
    print(f"  {'✅' if orden else '🔴'} {f}: la seccion de la 110 va ARRIBA de la de la 109")
    if not ok: fallos.append(f"{f}: historia previa alterada")
    if not orden: fallos.append(f"{f}: la 109 no esta arriba")

print("\n=== (4) LOS SLUGS DE DOMINIO NUEVOS: vivos y con concesion LEIDA (canal raw, nunca github.com)")
# Las 11 filas PUBLICADAS por la 110 (de los 14 de dominio nuevos, 3 no tienen concesion y
# NO se publican como fila usable: se publican como hueco declarado).
conc = {c["slug"]: c for c in json.load(open("compose/pasada110_concesiones.json", encoding="utf-8"))}
NUEVOS = [s for s, c in conc.items() if c.get("familia_LEIDA")]
SIN_CONCESION = [s for s, c in conc.items() if not c.get("familia_LEIDA")]
print(f"  publicables (con concesion LEIDA): {len(NUEVOS)}; sin concesion: {len(SIN_CONCESION)} "
      f"-> {SIN_CONCESION}")
# control POSITIVO y NEGATIVO del canal, antes de juzgar (`108-D6`)
def vive(slug):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True, timeout=120)
    try: return bool((json.loads(p.stdout).get("items") or []))
    except Exception: return None
print(f"  control POSITIVO `torvalds/linux` -> {vive('torvalds/linux')} (debe ser True)")
print(f"  control NEGATIVO (ver `110-D7`) -> {vive('gmilano/no-existe-xyz-109')} (debe ser False)")
for s in NUEVOS:
    v = vive(s); c = conc.get(s, {})
    fam = c.get("familia_LEIDA")
    ok = bool(v) and bool(fam)
    if not ok: fallos.append(f"{s}: vive={v} familia_leida={fam}")
    print(f"  {'✅' if ok else '🔴'} {s:<48} vive={v} familia={fam}"
          f"{' (REPARTO DOBLE: ' + str(c.get('TODAS_LAS_FAMILIAS')) + ')' if c.get('REPARTO_DOBLE') else ''}")

print("\n=== (5) SERIE DE RUIDO #50 publicada EXACTAMENTE una vez")
n49 = sum(len(re.findall(r'\*\*Serie de ruido #50\*\*', open(f, encoding="utf-8").read()))
          for f in CONTENIDO)
print(f"  {'✅' if n49 == 1 else '🔴'} apariciones de `**Serie de ruido #50**`: {n49}")
if n49 != 1: fallos.append(f"serie de ruido #50 aparece {n49} veces")

print("\n=== (6) NINGUNA seccion regional huerfana: las 4 regiones con bloque de la 110")
mk = open("intel/market.md", encoding="utf-8").read()
n_reg = len(re.findall(r'^#### Añadido pasada 110', mk, re.M))
print(f"  {'✅' if n_reg == 4 else '🔴'} bloques `#### Añadido pasada 110`: {n_reg} (se esperan 4)")
if n_reg != 4: fallos.append(f"bloques regionales de la 109: {n_reg}")

print("\n=== (7) ESTRUCTURA REGIONAL: un solo `## Opportunities by region`, 4 `###`, SIN `### Global`")
mk2 = open("intel/market.md", encoding="utf-8").read()
n_opp = len(re.findall(r'^## Opportunities by region', mk2, re.M))
n_glob = len(re.findall(r'^### Global', mk2, re.M))
n_solo_latam = len(re.findall(r'^## .*(solo|only).*LATAM', mk2, re.M | re.I))
print(f"  {'✅' if n_opp == 1 else '🔴'} `## Opportunities by region`: {n_opp} (se espera 1)")
print(f"  {'✅' if n_glob == 0 else '🔴'} `### Global`: {n_glob} (se esperan 0)")
print(f"  {'✅' if n_solo_latam == 0 else '🔴'} secciones solo-LATAM: {n_solo_latam} (se esperan 0)")
if n_opp != 1: fallos.append(f"`## Opportunities by region` aparece {n_opp} veces")
if n_glob: fallos.append(f"`### Global` aparece {n_glob} veces")

print("\n=== (8) PUNTERO REGIONAL: el publicado para la 111 debe medirse en el fichero VIVO")
lin2 = mk2.split("\n")
def _L(pat):
    for i, l in enumerate(lin2, 1):
        if re.match(pat, l): return i
vivo_p = [_L(r'^### North America$'), _L(r'^### EMEA$'), _L(r'^### APAC$'), _L(r'^### LATAM$'),
          _L(r'^## Posicionamiento Globant')]
pub = json.load(open("compose/pasada110_insercion_regional.json", encoding="utf-8"))["puntero_111"]
print(f"  medido en el fichero vivo: {vivo_p}")
print(f"  publicado para la 111    : {pub}")
print(f"  {'✅ COINCIDEN' if vivo_p == pub else '🔴 DESFASE ' + str([a-b for a,b in zip(vivo_p, pub)])}")
if vivo_p != pub: fallos.append(f"el puntero publicado no coincide con el fichero vivo: {vivo_p} vs {pub}")

print("\n=== (9) NINGUNA fila publicada SIN concesion leida")
top = open("repos/foundations.md", encoding="utf-8").read()
mal = [s for s in SIN_CONCESION
       if re.search(r'^\| \[' + re.escape(s.split("/")[-1]), top, re.M)]
print(f"  {'✅' if not mal else '🔴'} repos sin concesion publicados como fila de tabla usable: {mal}")

print("\n" + "="*70)
if fallos:
    print(f"🔴 PUERTA CERRADA: {len(fallos)} fallo(s)")
    for x in fallos: print(f"   - {x}")
    sys.exit(1)
print("✅ PUERTA ABIERTA: se puede commitear el contenido")
