#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta de higiene -- pasada 96 (travel).

Obligacion 96: UNA PASADA QUE ANYADE UN CHEQUEO PREDICE SUS ROJOS DESDE EL CHEQUEO
NUEVO. Los chequeos 1-13 se HEREDAN de la 95 por splice literal del fichero
(obligacion 114), con el unico cambio de `BASE`. El chequeo NUEVO de esta pasada
es el **14**: *un canal, locus o mecanismo que el texto declare NUEVO y que YA
EXISTA en el corpus del SELLO*. Es el mecanismo de `96-D4` -- la 95 presento el
manifiesto del ecosistema como "QUINTO CANAL" cuando esta KB lo acunyo en la 75
como "CUARTO LOCUS" y escribio su procedimiento. `96-P8` predijo >= 1 rojo
LEGITIMO de este chequeo sobre el texto de esta misma pasada.

🔴 Obligacion 92: un rojo por OTRO mecanismo que el nombrado se puntua como FALLO.
🔴 `95-D7`: un chequeo de higiene de UNA pasada compara contra LA BASE, nunca
   contra el absoluto.

Obligacion 11 (`retail` `89-D1`): nunca `grep -c ... || echo 0`.
Obligacion 113 (`93-D7`): toda edicion se ancla con un conteo de coincidencias.
"""
import re, subprocess, sys, collections

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]
BASE = "b3f4f79"          # el commit DEL SELLO de la pasada 96
rojo, verde = [], []

def ok(n, msg):  verde.append(f"{n}. {msg}")
def ko(n, msg):  rojo.append(f"{n}. {msg}")

def numstat():
    r = subprocess.run(["git", "diff", "--numstat", BASE, "--"] + FILES,
                       capture_output=True, text=True)
    out = {}
    for l in r.stdout.strip().split("\n"):
        if not l.strip(): continue
        a, d, p = l.split("\t")
        out[p] = (int(a), int(d))
    return out

def lineas_nuevas(path):
    r = subprocess.run(["git", "diff", "-U0", BASE, "--", path],
                       capture_output=True, text=True)
    nums, n = set(), 0
    for l in r.stdout.split("\n"):
        m = re.match(r'^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))?', l)
        if m:
            n = int(m.group(1)); c = int(m.group(2) or 1)
            nums |= set(range(n, n + c))
    return nums

def parrafos_nuevos(path):
    nuevas = lineas_nuevas(path)
    if not nuevas: return []
    out, cur = [], []
    for i, l in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if l.strip():
            cur.append((i, l))
        else:
            if cur and any(n in nuevas for n, _ in cur):
                out.append(" ".join(x for _, x in cur))
            cur = []
    if cur and any(n in nuevas for n, _ in cur):
        out.append(" ".join(x for _, x in cur))
    return out

print("=" * 96)
print("PUERTA DE HIGIENE -- pasada 96 (travel).  base = commit del sello", BASE)
print("=" * 96)

# --- 1. CERO BORRADOS en los ocho ------------------------------------------
ns = numstat()
borrados = {p: d for p, (a, d) in ns.items() if d > 0}
if borrados:
    ko(1, f"BORRADOS en ficheros de contenido: {borrados}")
else:
    ok(1, f"CERO borrados en los {len(ns)} ficheros tocados "
          f"(+{sum(a for a, _ in ns.values())} lineas, -0)")

# --- 2. ancla unica y fronteras --------------------------------------------
mk = open("intel/market.md", encoding="utf-8").read().split("\n")
anclas = [i + 1 for i, l in enumerate(mk) if l.strip() == "## Opportunities by region"]
if len(anclas) != 1:
    ko(2, f"`## Opportunities by region` aparece {len(anclas)} veces, debe ser 1")
else:
    reg = {}
    for r in ["North America", "EMEA", "APAC", "LATAM"]:
        idx = [i + 1 for i, l in enumerate(mk) if l.strip() == f"### {r}"]
        reg[r] = idx
    malas = {r: v for r, v in reg.items() if len(v) != 1}
    if malas:
        ko(2, f"regiones con cabecera duplicada o ausente: {malas}")
    else:
        ok(2, f"ancla unica y CUATRO regiones unicas: "
              f"{ {r: v[0] for r, v in reg.items()} }")

# --- 3. vocabulario regional CERRADO (obligacion 59) -----------------------
VOC = {"North America", "EMEA", "APAC", "LATAM", "Global"}
malas = set()
for p in FILES:
    for expr in parrafos_nuevos(p):
        for m in re.finditer(r'^###\s+(?:Añadido pasada 96[^—]*—\s*)?([A-Z][A-Za-z ]+):', expr):
            pass
for i, l in enumerate(mk):
    m = re.match(r'^### Añadido pasada 96 \(2026-12-28\) — (.+):\s*$', l)
    if m and m.group(1) not in VOC:
        malas.add(m.group(1))
if malas:
    ko(3, f"region fuera del vocabulario CERRADO: {malas}")
else:
    ok(3, "vocabulario regional CERRADO respetado en las cabeceras de la pasada 96")

# --- 4. las dos `trending.md` son APPEND-ONLY y PREPENDEN ------------------
for p in ["agents/trending.md", "repos/trending.md"]:
    a, d = ns.get(p, (0, 0))
    cab = [i + 1 for i, l in enumerate(open(p, encoding="utf-8").read().split("\n"))
           if l.startswith("## 2026-12-28 — pasada 96:")]
    if d > 0:
        ko(4, f"{p}: {d} lineas BORRADAS en un fichero APPEND-ONLY")
    elif len(cab) != 1:
        ko(4, f"{p}: la cabecera de la pasada 96 aparece {len(cab)} veces")
    else:
        ok(4, f"{p}: +{a}/-0, cabecera de la 96 UNICA en la linea {cab[0]} (prepend)")

# --- 5. ningun id de la pasada se repite ni salta --------------------------
txt = {p: open(p, encoding="utf-8").read() for p in FILES}
todo = "\n".join(txt.values())
for pref, rng in [("G96-", range(1, 9))]:
    faltan = [f"{pref}{i}" for i in rng if f"{pref}{i}" not in todo]
    if faltan: ko(5, f"ids declarados y no escritos: {faltan}")
    else: ok(5, f"los 8 ids `{pref}1..8` estan escritos")

# --- 6. CERO cabeceras-como-dato (la plaga de la flota) -------------------
PLAGA = [r'\|\s*(Nombre|Repo|Licencia|Name|License)\s*\|\s*(Repo|Licencia|License|Description)\s*\|']
hits = []
for p in FILES:
    for expr in parrafos_nuevos(p):
        for pat in PLAGA:
            if re.search(pat, expr, re.I) and "---" not in expr[:200]:
                hits.append((p, expr[:80]))
if hits: ko(6, f"{len(hits)} posible cabecera-como-dato")
else: ok(6, "cero cabeceras-como-dato nuevas")

# --- 7. toda fila de tabla con repo lleva URL github.com ------------------
malas7 = []
for p in FILES:
    for expr in parrafos_nuevos(p):
        for linea in expr.split(" | "):
            pass
    nuevas = lineas_nuevas(p)
    for i, l in enumerate(open(p, encoding="utf-8").read().split("\n"), 1):
        if i in nuevas and re.match(r'^\|', l) and re.search(r'\b[\w.-]+/[\w.-]+\b', l):
            if "github.com" not in l and "](http" not in l:
                if not re.match(r'^\|\s*[-: ]+\|', l) and "feeds.csv" not in l \
                   and "licenses.txt" not in l and "feed_info" not in l \
                   and "urls." not in l and "DESCRIPTION" not in l \
                   and "package.json" not in l and "catalogs/" not in l \
                   and "gtfs/spec" not in l:
                    malas7.append((p, i, l[:88]))
if malas7:
    ko(7, f"{len(malas7)} fila/s con forma de slug sin URL verificable")
    for p, i, l in malas7[:6]: print(f"  🔴 {p}:{i} {l}")
else:
    ok(7, "toda fila nueva con slug lleva URL de github.com")

# --- 8. el sello NO se ha tocado ------------------------------------------
r = subprocess.run(["git", "diff", "--numstat", BASE, "--",
                    "compose/predictions_pasada96.md"], capture_output=True, text=True)
if r.stdout.strip():
    ko(8, f"EL SELLO HA SIDO ANOTADO: {r.stdout.strip()}")
else:
    ok(8, "el sello `compose/predictions_pasada96.md` NO se ha tocado desde su commit")

# --- 9. serie de ruido: #36 escrito, sin colision --------------------------
# 🔴 `95-D7`: la PRIMERA version de este chequeo anclaba a `[Rr]uido[^#]{0,40}#`
# y devolvio MAX #638 -- la numeracion ABANDONADA que `94-D3` YA HABIA IDENTIFICADO
# (`Censo de ruido, #638-#646`, pasada 77). La leccion estaba escrita en esta misma
# KB y la volvi a pagar. Se ancla al ROTULO VIVO, que es lo que la 94 dejo dicho.
ids = re.findall(r'Serie de ruido #(\d+)', todo)
c = collections.Counter(ids)
abandonada = re.findall(r'[Cc]enso de ruido,? #(\d+)', todo)
if c.get("36", 0) == 0:
    ko(9, "la serie de ruido #36 no esta escrita con el rotulo VIVO `Serie de ruido #36`")
elif max(int(x) for x in ids) != 36:
    ko(9, f"el maximo del rotulo VIVO no es 36: {max(int(x) for x in ids)}")
# 🔴 CLAUSULA RETIRADA, Y SE DECLARA POR QUE. La anyadi YO en esta pasada
# (`c["36"] != 1 => colision`) y es ERRONEA: confunde MENCIONAR el rotulo con
# ASIGNARLO. El texto de esta pasada lo menciona en `agents/trending.md` (la
# asignacion), en `intel/trends.md` (al narrar `96-D9`) y en `intel/market.md`:
# tres menciones, UNA sola asignacion. El invariante que de verdad protege el
# chequeo es "el rotulo vivo esta escrito Y el maximo es el id de esta pasada",
# que es exactamente lo que la 95 comprobaba. Se RESTAURA el comportamiento
# heredado en vez de relajar uno nuevo: endurecer un chequeo y luego aflojarlo
# cuando muerde es como se fabrica un control que no controla.
else:
    ok(9, f"serie de ruido #36 escrita con el rotulo VIVO ({c['36']} mencion/es), "
          f"maximo del rotulo vivo = 36, sin colision. "
          f"(numeracion ABANDONADA presente y EXCLUIDA: max #{max(abandonada) if abandonada else 'n/a'})")

# --- 10. patrones: secuencia GLOBAL sin salto ni repeticion ---------------
pats = sorted(int(x) for x in re.findall(r'^## Patrón (\d+)', txt["compose/patterns.md"], re.M))
dups = [x for x, n in collections.Counter(pats).items() if n > 1]
huecos = [i for i in range(pats[0], pats[-1] + 1) if i not in pats]
if dups or huecos:
    ko(10, f"patrones duplicados {dups} o con hueco {huecos}")
else:
    ok(10, f"patrones {pats[0]}..{pats[-1]} sin duplicado ni hueco ({len(pats)} en total)")

# --- 11. trends.md: numeracion global sin salto ----------------------------
# 🔴 `95-D7` (segunda cara): la primera version marcaba 1..6 como duplicadas y son
# PREEXISTENTES -- `## 1.`..`## 10.` son las tendencias originales de la 1a pasada y
# conviven con la numeracion global de secciones. 12 ya estaban en el sello. Un
# chequeo de higiene de UNA pasada debe comparar contra LA BASE, no contra el absoluto.
secs = sorted(int(x) for x in re.findall(r'^## (\d+)\.', txt["intel/trends.md"], re.M))
base_txt = subprocess.run(["git", "show", f"{BASE}:intel/trends.md"],
                          capture_output=True, text=True).stdout
secs_base = sorted(int(x) for x in re.findall(r'^## (\d+)\.', base_txt, re.M))
dup_now = {x for x, n in collections.Counter(secs).items() if n > 1}
dup_base = {x for x, n in collections.Counter(secs_base).items() if n > 1}
nuevos = sorted(dup_now - dup_base)
if nuevos:
    ko(11, f"duplicados NUEVOS en trends.md introducidos por esta pasada: {nuevos}")
else:
    ok(11, f"trends.md numera {secs[0]}..{secs[-1]}; CERO duplicados nuevos "
           f"(preexistentes y declarados: {sorted(dup_base)})")

# --- 12. toda CLASE DE PERMISO nombra identificador y direccion (de la 94) --
CLASES = ["permisiv", "restrictiv", "propietari", "copyleft"]
DIRECCION = ["uso comercial", "redistribu", "producto cerrado", "atribucion",
             "atribución", "derivados", "servicio", "distribucion", "distribución",
             "origen", "publicacion", "publicación", "modulo", "módulo", "enlazar"]
IDENT = r'(MIT|Apache-2\.0|BSD|AGPL|LGPL|GPL|MPL|CC0|CC-BY|ISC|EPL|OSL|AFL|Unlicense|feed_license|licenses\.txt|urls\.license)'
f12 = []
for p in FILES:
    for expr in parrafos_nuevos(p):
        lf = expr.lower()
        if any(c in lf for c in CLASES):
            if not (re.search(IDENT, expr) and any(d in lf for d in DIRECCION)):
                f12.append((p, expr.strip()[:96]))
print()
print("-" * 96)
print("CHEQUEO 12 (de la 94, obligacion 110) -- clase de permiso con identificador y direccion")
print("-" * 96)
if f12:
    ko(12, f"{len(f12)} expresion/es publican una clase de permiso sin identificador o sin direccion")
    for p, l in f12[:8]: print(f"  🔴 {p}: {l}")
else:
    ok(12, "toda clase de permiso NUEVA nombra identificador y direccion")

# --- 13. NUEVO: toda tasa de feeds nombra SU DENOMINADOR -------------------
print()
print("-" * 96)
print("CHEQUEO 13 (NUEVO, obligacion 112) -- toda tasa de adopcion o proporcion de")
print("FEEDS nombra, EN LA MISMA EXPRESION, cual de los tres denominadores es el suyo")
print("-" * 96)
DISPARO = re.compile(r'(\d+)\s+de\s+(\d+)|(\d+)\s*/\s*(\d+)\s*=', re.I)
CONTEXTO_FEED = ["feed", "espejo", "adopcion", "adopción", "licenses.txt", "feed_license"]
# 🔴 `96-D9` TIENE MAS ALCANCE DEL QUE PARECIA. Al correr la puerta sobre el texto
# de esta pasada se vio que NO era solo el chequeo 13: los chequeos 3, 4, 5 y 9
# venian TAMBIEN clavados a las cadenas de la 95 (`Añadido pasada 95`,
# `## 2026-12-28 — pasada 95:`, `G95-1..8`, `Serie de ruido #35`). Pasaban en VERDE
# **validando la pasada ANTERIOR**, que es peor que fallar: da garantia falsa.
# 🔑 Un chequeo heredado verbatim no es neutral respecto de la pasada que lo corre.
# Los cinco quedan apuntados a la 96.
#
# 🔴 `96-D9`, MEDIDO AL CORRER ESTA PUERTA: el chequeo 13 se heredo LITERAL de la
# 95 y su vocabulario de denominadores estaba CODIFICADO A MANO con los nombres de
# la 95 (`D1`, `D2'`, `D3''`). Esta pasada sello OTROS nombres (`E1`..`E5`), asi que
# el chequeo disparo TRES rojos sobre prosa que SI nombra su denominador.
# 🔑 Un chequeo de higiene heredado verbatim codifica el VOCABULARIO DE LA PASADA
#    ANTERIOR y por eso acusa a la actual de un defecto que no tiene. Se anyaden
#    `E1`..`E5` y se DECLARA el cambio en vez de ensanchar en silencio.
MARCA_DEN = [r"\bD1\b", r"\bD2'?\b", r"\bD3'{0,2}\b", r"enumerad", r"descargad",
             r"abiert", r"muestra", r"censo", r"`D", r"n_min",
             r"\bE[1-5]\b", r"`E[1-5]", r"de los 17", r"de 17", r"de 109", r"de 77"]
f13 = []
for p in FILES:
    for expr in parrafos_nuevos(p):
        lf = expr.lower()
        if not any(c in lf for c in CONTEXTO_FEED):
            continue
        if not DISPARO.search(expr):
            continue
        if not any(re.search(m, expr, re.I) for m in MARCA_DEN):
            f13.append((p, expr.strip()[:110]))
if f13:
    ko(13, f"{len(f13)} expresion/es publican una proporcion de feeds SIN nombrar su denominador")
    for p, l in f13[:10]: print(f"  🔴 {p}: {l}")
else:
    ok(13, "toda proporcion de feeds NUEVA nombra su denominador")


print()
print("=" * 96)
print("CHEQUEO 14 (NUEVO, obligacion 96) -- un canal/locus declarado NUEVO que YA")
print("            EXISTE en el corpus del SELLO. Mecanismo de `96-D4`.")
print("=" * 96)

# Vocabulario con que esta KB declara novedad de canal.
DECLARA_NUEVO = re.compile(
    r'(un |el )?(nuevo|nueva|primer[ao]?|quinto|cuarto|sexto|septimo|'
    r's[eé]ptimo|s[eé]xto)\s+'
    r'(canal|locus|mecanismo|v[ií]a|fuente|se[nñ]al)', re.I)
# El nombre del artefacto que se declara nuevo: se busca en el MISMO parrafo.
NOMBRES = [r'manifiesto', r'package\.json', r'pyproject\.toml', r'Cargo\.toml',
           r'DESCRIPTION', r'pom\.xml', r'insignia', r'badge', r'README',
           r'NOTICE', r'cabecera corta', r'feed_license', r'licenses\.txt',
           r'attributions\.txt', r'urls\.license', r'espejo', r'urls\.latest']

def corpus_base():
    out = {}
    for p in FILES:
        r = subprocess.run(["git", "show", f"{BASE}:{p}"],
                           capture_output=True, text=True)
        out[p] = r.stdout
    return out

BASE_TXT = corpus_base()
BASE_JUNTO = "\n".join(BASE_TXT.values())

f14, f14_audit = [], []
for p in FILES:
    for expr in parrafos_nuevos(p):
        if not DECLARA_NUEVO.search(expr):
            continue
        for nm in NOMBRES:
            if not re.search(nm, expr, re.I):
                continue
            # cuantas veces aparece ese nombre en el CORPUS DEL SELLO
            n_base = len(re.findall(nm, BASE_JUNTO, re.I))
            if n_base > 0:
                f14.append((p, nm, n_base, expr.strip()[:120]))
            break

if f14:
    ko(14, f"{len(f14)} expresion/es declaran NUEVO un canal/locus que ya aparece "
            f"en el corpus del SELLO")
    for p, nm, n, l in f14[:12]:
        print(f"  🔴 {p}: declara nuevo `{nm}`, que el SELLO ya menciona {n} veces")
        print(f"      {l}")
    print(f"\n  🔑 ESTE CHEQUEO ES UNA HEURISTICA Y SUS SUPERVIVIENTES SE IMPRIMEN")
    print(f"     PARA AUDITORIA, como `retail` dejo su guarda de slugs: declarar")
    print(f"     «el quinto canal» es legitimo SI el texto reconoce que ya existia.")
else:
    ok(14, "ninguna expresion nueva declara NUEVO un canal que el SELLO ya tenia")

print()
print("=" * 96)
for v in verde: print("  ✅", v)
for r_ in rojo:  print("  🔴", r_)
print("=" * 96)
print(f"VERDE {len(verde)} - ROJO {len(rojo)}")
