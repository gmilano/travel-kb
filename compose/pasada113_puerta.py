#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 113 (travel). Se ejecuta ANTES del commit de contenido. CERO RED.
Si algo no pasa, el commit NO se hace. Cada comprobacion dice por que existe."""
import json, re, subprocess, sys

CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
REGIONES = {"North America","EMEA","APAC","LATAM","Global"}
fallos, avisos = [], []

def chk(cond, etiqueta, detalle=""):
    print(f"  {'OK ' if cond else 'MAL'} {etiqueta}" + (f"  -- {detalle}" if detalle else ""))
    if not cond: fallos.append(etiqueta)

print("=== (1) FRONTMATTER y VOCABULARIO CERRADO de region")
for f in CONT:
    txt = open(f, encoding="utf-8").read()
    m = re.match(r'^---\nindustry: travel\nregion: ([^\n]+)\nupdated: (\d{4}-\d{2}-\d{2})\n---\n', txt)
    chk(bool(m), f"{f}: frontmatter con industry/region/updated")
    if m:
        chk(m.group(1).strip() in REGIONES, f"{f}: region en vocabulario cerrado",
            f"region={m.group(1)!r}")
        chk(m.group(2) == "2026-12-29", f"{f}: updated al dia", m.group(2))

print("\n=== (2) NI UNA FILA DE CABECERA O DE EJEMPLO COMO DATO")
# el fallo que esta KB y `retail` han pagado: `| Nombre | Repo | Licencia |` compilado como entidad
RX_EJEMPLO = re.compile(r'^\|\s*(nombre|name|repo|licencia|license|plataforma|agente|ejemplo|'
                        r'tu[- ]?repo|owner/repo|usuario/repo|xxx|todo|tbd|placeholder)\s*\|',
                        re.I)
malas = []
for f in CONT:
    for i, l in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
        if RX_EJEMPLO.match(l.strip()):
            # una cabecera legitima va SEGUIDA de la linea de separacion `|---|`
            malas.append((f, i, l.strip()[:90]))
# 🔴 `111-D6`, impreso por la propia puerta: el detector suponia tablas por COLUMNAS y
# marcaba las TRANSPUESTAS, donde la primera celda es el nombre del campo y las demas son
# dato real (`| Licencia | **ninguna** | **MIT** |`). 5 falsos positivos, los 5 preexistentes.
# Regla correcta: es fila de ejemplo solo si TODAS sus celdas son nombres de campo o relleno.
RX_CELDA = re.compile(r'^\s*(nombre|name|repo|repositorio|licencia|license|plataforma|agente|'
                      r'stars|descripci[oó]n|ejemplo|tu[- ]?repo|owner/repo|usuario/repo|xxx|'
                      r'todo|tbd|placeholder|\.\.\.|-+|)\s*$', re.I)
reales = []
for f, i, l in malas:
    ls = open(f, encoding="utf-8").read().splitlines()
    sig = ls[i].strip() if i < len(ls) else ""
    if re.match(r'^\|[\s:-]+\|', sig):
        continue                      # cabecera legitima: la sigue la linea de separacion
    celdas = [c for c in l.strip().strip('|').split('|')]
    celdas_limpias = [re.sub(r'[*`]', '', c) for c in celdas]
    if all(RX_CELDA.match(c) for c in celdas_limpias):
        reales.append((f, i, l))      # TODAS las celdas son nombre de campo => fila de ejemplo
chk(not reales, "ninguna fila de cabecera/ejemplo suelta como dato",
    f"{len(malas)} cabeceras legitimas (seguidas de `|---|`), {len(reales)} sueltas")
for f, i, l in reales[:10]: print(f"       🔴 {f}:{i}  {l}")

print("\n=== (3) SERIE DE RUIDO: publicacion canonica UNICA")
ruido = json.load(open("compose/pasada113_ruido_resultado.json", encoding="utf-8"))["id_publicado"]
pat = re.compile(r'\*\*Serie de ruido #%d\*\*' % ruido)
donde = {f: len(pat.findall(open(f, encoding="utf-8").read())) for f in CONT}
total = sum(donde.values())
chk(donde["agents/trending.md"] == 1, f"#{ruido} publicado en agents/trending.md exactamente 1 vez")
chk(total == 1, f"#{ruido} aparece 1 sola vez como PUBLICACION en los 8 ficheros",
    f"{ {k:v for k,v in donde.items() if v} }")
cruz = sum(1 for f in CONT if re.search(r'Serie de ruido #%d\b' % ruido, open(f, encoding="utf-8").read()))
print(f"       (referencias cruzadas sin negrita, permitidas: aparece en {cruz} ficheros en total)")

print("\n=== (4) `intel/market.md`: UNA seccion regional, CUATRO `###`, sin `### Global`")
mk = open("intel/market.md", encoding="utf-8").read()
chk(len(re.findall(r'^## Opportunities by region\s*$', mk, re.M)) == 1,
    "exactamente una `## Opportunities by region`")
chk(not re.search(r'^### Global\s*$', mk, re.M), "no existe `### Global`")
chk(len(re.findall(r'^### (North America|EMEA|APAC|LATAM)\s*$', mk, re.M)) == 4,
    "exactamente cuatro cabeceras regionales")
for r in ("North America","EMEA","APAC","LATAM"):
    chk(f"#### Añadido pasada 113" in mk.split(f"### {r}\n")[1][:600] if f"### {r}\n" in mk else False,
        f"{r}: lleva su bloque `#### Añadido pasada 113`")
chk(not re.search(r'^## .*s[oó]lo[- ]LATAM', mk, re.M | re.I), "ninguna seccion solo-LATAM")

print("\n=== (5) CERO BORRADOS en los ocho ficheros de contenido")
num = subprocess.run(["git","diff","--numstat","--","*.md"], capture_output=True, text=True).stdout
mas = men = 0
for l in num.splitlines():
    p = l.split("\t")
    if len(p) == 3 and p[2] in CONT:
        mas += int(p[0]); men += int(p[1])
        if int(p[1]) != 0: avisos.append(f"{p[2]} con {p[1]} borrados")
chk(men == 0, f"cero lineas borradas en los 8 ficheros", f"+{mas} / -{men}")

print("\n=== (6) TODA URL de github.com nueva, con su concesion LEIDA")
conc = {x["slug"].lower(): x for x in
        json.load(open("compose/pasada113_concesiones.json", encoding="utf-8"))["lecturas"]}
# los repos ya presentes en el corpus y re-citados esta pasada salen de los crudos de las 12 agujas
_cru = json.load(open("compose/pasada113_agujas12_crudo.json", encoding="utf-8"))
for _v in _cru["por_termino"].values():
    for _f in _v["fichas"]:
        conc.setdefault(_f["slug"].lower(), {"slug": _f["slug"], "via": "ficha de aguja"})
for _s in json.load(open("compose/pasada113_in_name.json", encoding="utf-8")).values():
    for _f in _s.get("fichas", []):
        conc.setdefault(_f["slug"].lower(), {"slug": _f["slug"], "via": "ficha in:name"})
for _k, _s in json.load(open("compose/pasada113_sin_orden.json", encoding="utf-8")).items():
    for _sl in _s.get("slugs", []):
        conc.setdefault(_sl.lower(), {"slug": _sl, "via": "ficha sin sort"})
diff = subprocess.run(["git","diff","-U0","--","*.md"], capture_output=True, text=True).stdout
nuevos = set()
for l in diff.splitlines():
    if l.startswith("+") and not l.startswith("+++"):
        for m in re.finditer(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)', l):
            nuevos.add(m.group(1).rstrip('.,);:').lower())
ya = set()
for f in CONT:
    base = subprocess.run(["git","show",f"HEAD:{f}"], capture_output=True, text=True).stdout
    for m in re.finditer(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)', base):
        ya.add(m.group(1).rstrip('.,);:').lower())
de_verdad_nuevos = sorted(nuevos - ya)
sin_lectura = [s for s in de_verdad_nuevos if s not in conc]
chk(not sin_lectura, f"las {len(de_verdad_nuevos)} URLs nuevas tienen concesion leida",
    f"sin lectura: {sin_lectura}" if sin_lectura else "todas")

print("\n=== (7) los dos `trending.md` conservan su historia (APPEND-ONLY)")
for f in ("agents/trending.md","repos/trending.md"):
    base = subprocess.run(["git","show",f"HEAD:{f}"], capture_output=True, text=True).stdout
    ahora = open(f, encoding="utf-8").read()
    cabeceras_base = re.findall(r'^## 20\d\d-\d\d-\d\d[^\n]*$', base, re.M)
    faltan = [c for c in cabeceras_base if c not in ahora]
    chk(not faltan, f"{f}: las {len(cabeceras_base)} cabeceras fechadas previas siguen presentes",
        f"faltan {len(faltan)}")

print("\n" + "="*78)
if avisos:
    print("AVISOS:"); [print("  .. " + a) for a in avisos]
if fallos:
    print(f"🔴 LA PUERTA CIERRA EL COMMIT: {len(fallos)} comprobaciones fallan")
    for f_ in fallos: print(f"   - {f_}")
    sys.exit(1)
print("✅ LA PUERTA ABRE: todas las comprobaciones pasan")
json.dump({"fallos": fallos, "avisos": avisos, "lineas_mas": mas, "lineas_menos": men,
           "urls_nuevas": de_verdad_nuevos, "ruido": ruido},
          open("compose/pasada113_puerta.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
