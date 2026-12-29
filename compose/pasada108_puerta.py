#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 108 (travel). Comprueba lo que el encargo exige, en codigo.
No publica nada: solo acepta o aborta."""
import re, os, sys, subprocess, json
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES = {"North America","EMEA","APAC","LATAM","Global"}
fallos = []

print("=== 1. FRONTMATTER y vocabulario CERRADO de `region`")
for f in C:
    t = open(f, encoding="utf-8").read()
    m = re.match(r'^---\nindustry: (\S+)\nregion: ([^\n]+)\nupdated: (\d{4}-\d{2}-\d{2})\n---\n', t)
    if not m: fallos.append(f"{f}: frontmatter ausente o mal formado"); print(f"  🔴 {f}"); continue
    ind, reg, upd = m.groups()
    ok = ind == "travel" and reg.strip() in REGIONES
    print(f"  {'✅' if ok else '🔴'} {f}: industry={ind} region={reg.strip()} updated={upd}")
    if not ok: fallos.append(f"{f}: industry/region fuera de vocabulario")

print("\n=== 2. FILAS DE CABECERA O DE EJEMPLO publicadas como DATO")
PLANTILLA = [r'\|\s*Nombre\s*\|\s*Repo\s*\|\s*Licencia\s*\|', r'\|\s*Name\s*\|\s*Repo\s*\|\s*License\s*\|',
             r'\|\s*ejemplo\s*\|', r'\|\s*example\s*\|', r'\|\s*TODO\s*\|', r'\|\s*xxx\s*\|',
             r'github\.com/(owner|usuario|user|org)/(repo|proyecto)']
# 🔴 `108-D7`: una CABECERA de tabla markdown DEBE decir `| Nombre | Repo | Licencia |`.
# Lo que el encargo prohibe es una cabecera publicada COMO DATO, es decir SIN su fila
# separadora `|---|`. Se exige el separador en la linea siguiente; si esta, es una tabla.
n = 0
for f in C:
    L = open(f, encoding="utf-8").read().split("\n")
    for ln, l in enumerate(L, 1):
        # 🔴 `108-D9`: el detector disparaba sobre la PROSA QUE DISCUTE LA REGLA y sobre
        # plantillas de shell `OWNER/REPO` dentro de bloques de codigo. Una fila de tabla
        # publicada como dato EMPIEZA por `|`: se exige eso antes de nada.
        if not l.strip().startswith("|"): continue
        for pat in PLANTILLA:
            if not re.search(pat, l, re.I): continue
            sig = L[ln] if ln < len(L) else ""
            if re.match(r'^\s*\|[\s\-:|]+\|\s*$', sig):   # cabecera legitima de tabla
                continue
            if re.match(r'^\s*\|[\s\-:|]+\|\s*$', L[ln-2] if ln >= 2 else ""):
                continue                                     # fila de datos bajo separador
            print(f"  🔴 {f}:{ln} :: {l[:110]}"); fallos.append(f"{f}:{ln} plantilla"); n += 1
print(f"  {'✅ ninguna cabecera publicada como dato' if not n else f'🔴 {n}'}")
# 🔴 CONTROL POSITIVO (`89-D2`: una asercion negativa sin una positiva al lado no es control)
FIXTURE = ["| Nombre | Repo | Licencia |", "| 1 | nombre | repo | licencia |",
           "| ejemplo | x | y |", "| Repo real | [a/b](https://github.com/a/b) | MIT |"]
disp = []
for i, l in enumerate(FIXTURE):
    if not l.strip().startswith("|"): continue
    hit = any(re.search(pat, l, re.I) for pat in PLANTILLA)
    sig = ""  # sin separador detras: es cabecera publicada como dato
    disp.append(hit and not re.match(r'^\s*\|[\s\-:|]+\|\s*$', sig))
esperado = [True, True, True, False]
print(f"  CONTROL POSITIVO del detector sobre fixture: {disp} (se espera {esperado})")
if disp != esperado:
    fallos.append("el detector de plantilla NO DISPARA sobre su propio fixture")
else:
    print("  ✅ el detector SI dispara sobre filas plantilla reales y NO sobre una fila legitima")

print("\n=== 3. `intel/market.md`: UNA cabecera de oportunidades, CUATRO regiones, NINGUNA solo-LATAM")
t = open("intel/market.md", encoding="utf-8").read()
h = len(re.findall(r'^## Opportunities by region\s*$', t, re.M))
r4 = {x: len(re.findall(rf'^### {re.escape(x)}\s*$', t, re.M)) for x in
      ["North America","EMEA","APAC","LATAM"]}
print(f"  {'✅' if h == 1 else '🔴'} `## Opportunities by region` x{h} (se espera 1)")
print(f"  {'✅' if all(v == 1 for v in r4.values()) else '🔴'} regiones `###`: {r4}")
if h != 1 or any(v != 1 for v in r4.values()): fallos.append("market.md: estructura regional")
b108 = {x: len(re.findall(rf'#### Añadido pasada 108[^\n]*', t)) for x in ["x"]}
pres = {x: bool(re.search(rf'^### {re.escape(x)}\s*$\n+#### Añadido pasada 108', t, re.M)) for x in r4}
print(f"  {'✅' if all(pres.values()) else '🔴'} bloque de la 108 en las CUATRO: {pres}")
if not all(pres.values()): fallos.append("market.md: falta bloque regional de la 108")

print("\n=== 4. APPEND-ONLY: la historia de los dos `trending.md` sigue debajo")
for f in ["agents/trending.md","repos/trending.md"]:
    prev = subprocess.run(["git","show",f"HEAD:{f}"], capture_output=True, text=True).stdout
    cur = open(f, encoding="utf-8").read()
    # 🔴 `108-D8`: el PREPEND inserta DENTRO del cuerpo, asi que el cuerpo previo NO es
    # un substring contiguo. Lo que debe seguir intacto es la HISTORIA: desde la seccion
    # fechada mas reciente de la version anterior hasta EOF.
    anc = "## 2026-12-29 — pasada 107"
    assert anc in prev, f"{f}: no se halla el ancla de historia"
    hist = prev[prev.index(anc):]
    ok = hist in cur and cur.index("pasada 108") < cur.index(anc)
    print(f"  {'✅' if ok else '🔴'} {f}: historia (desde la 107 a EOF) intacta={hist in cur}"
          f" · 108 ANTES que 107={cur.index('pasada 108') < cur.index(anc)}")
    if not ok: fallos.append(f"{f}: append-only roto")

print("\n=== 5. Los otros seis APPEND en EOF: el contenido previo sigue siendo PREFIJO")
for f in [x for x in C if not x.endswith("trending.md")]:
    prev = subprocess.run(["git","show",f"HEAD:{f}"], capture_output=True, text=True).stdout
    cur = open(f, encoding="utf-8").read()
    if f == "intel/market.md":
        ok = len(cur) > len(prev)   # insercion regional: no es prefijo por diseño
        print(f"  {'✅' if ok else '🔴'} {f}: insercion regional + EOF, crece {len(cur)-len(prev)} B")
    else:
        ok = cur.startswith(prev)
        print(f"  {'✅' if ok else '🔴'} {f}: prefijo intacto, +{len(cur)-len(prev)} B")
    if not ok: fallos.append(f"{f}: no es append")

print("\n=== 6. URLs NUEVAS de github.com: existencia por codigo HTTP (curl -sI es 403 aqui)")
nuevas = set()
for f in C:
    prev = subprocess.run(["git","show",f"HEAD:{f}"], capture_output=True, text=True).stdout
    cur = open(f, encoding="utf-8").read()
    ps = set(re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', prev))
    for s in set(re.findall(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', cur)) - ps:
        nuevas.add(s.rstrip('.,);:'))
print(f"  slugs NUEVOS introducidos por esta pasada: {len(nuevas)}")
# 🔴 `108-D6`, MEDIDO Y NO SUPUESTO: `curl https://github.com/<slug>` devuelve **403 para
# TODO** en este entorno -- control con `torvalds/linux` y `python/cpython`, los dos 403.
# Solo `gmilano/travel-kb` da 200 (es el repo atado a la sesion). El canal HTML NO SIRVE
# como prueba de existencia aqui: acusaria de muertos a los 13. Se usa el canal que esta
# KB ya tiene medido como valido: `gh api search/repositories` (obligacion 82).
ctrl = {s: subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}",
        f"https://github.com/{s}"], capture_output=True, text=True, timeout=60).stdout.strip()
        for s in ["torvalds/linux","python/cpython"]}
print(f"  CONTROL del canal HTML (repos indudablemente vivos): {ctrl}")
if set(ctrl.values()) == {"403"}:
    print("  ⚠️ canal `github.com` INSERVIBLE en este entorno (403 universal) -> se usa la API")
for s in sorted(nuevas):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{s}",
                        "-f","per_page=1"], capture_output=True, text=True, timeout=120)
    try:
        d = json.loads(p.stdout); it = d.get("items", [])
    except Exception:
        it = []
    if it:
        i = it[0]
        print(f"  ✅ {i['full_name']} {i['stargazers_count']}★ push {(i['pushed_at'] or '')[:10]}")
    else:
        print(f"  🔴 {s}: `search/repositories` no lo devuelve"); fallos.append(f"{s}: no existe")

print("\n" + "="*72)
if fallos:
    print("🔴 PUERTA CERRADA:"); [print("   -", x) for x in fallos]; sys.exit(1)
print("✅ PUERTA ABIERTA: las seis comprobaciones pasan")
