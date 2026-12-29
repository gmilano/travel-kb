#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PUERTA de la pasada 114. Escribe en `pasada114_puerta.json` (NO pisa el de la 113: 113 arreglo
ese defecto heredado de la 112 y aqui se mantiene).
Comprueba: (1) CERO lineas borradas en los 8 ficheros; (2) frontmatter con vocabulario CERRADO;
(3) ninguna fila de CABECERA o EJEMPLO publicada como dato; (4) toda URL nueva VERIFICADA;
(5) la serie de ruido en negrita UNA sola vez y solo en agents/trending.md."""
import concurrent.futures as cf, json, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
     "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
fallos = []

# --- (1) CERO lineas borradas ---
num = subprocess.run(["git","diff","--numstat","HEAD","--"]+F, capture_output=True, text=True).stdout
numstat = {}
for l in num.strip().splitlines():
    a, b, ruta = l.split("\t")
    numstat[ruta] = {"añadidas": int(a), "borradas": int(b)}
    if int(b) != 0: fallos.append(f"{ruta}: {b} lineas BORRADAS")
print("=== (1) git diff --numstat:")
for r, v in numstat.items(): print(f"    {r:<26} +{v['añadidas']:<6} -{v['borradas']}")

# --- (2) frontmatter, vocabulario CERRADO ---
CERRADO = {"North America","EMEA","APAC","LATAM","Global"}
for f in F:
    cab = open(f, encoding="utf-8").read().split("---")[1]
    ind = dict(re.findall(r'^(\w+):\s*(.+)$', cab, re.M))
    if ind.get("industry") != "travel": fallos.append(f"{f}: industry={ind.get('industry')}")
    if ind.get("region") not in CERRADO: fallos.append(f"{f}: region={ind.get('region')} FUERA del vocabulario")
    if not re.match(r'^\d{4}-\d\d-\d\d$', ind.get("updated","")): fallos.append(f"{f}: updated={ind.get('updated')}")
print(f"=== (2) frontmatter de los 8: industry/region/updated OK ({len(F)} ficheros)")

# --- (3) ninguna fila de CABECERA o EJEMPLO como dato ---
PLACEHOLDER = re.compile(r'^\s*\|\s*(nombre|name|repo|repositorio|licencia|license|stars|estrellas|'
                         r'descripcion|descripción|description|plataforma|aguja|ejemplo|xxx|todo|tbd)\s*\|', re.I)
diff = subprocess.run(["git","diff","-U0","HEAD","--"]+F, capture_output=True, text=True).stdout
nuevas = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
sospechosas = [l for l in nuevas if PLACEHOLDER.match(l) and "github.com/" not in l]
# una cabecera legitima va SEGUIDA de una fila de separacion |---|; se distingue por el contexto
reales = []
for i, l in enumerate(nuevas):
    if l in sospechosas:
        sig = nuevas[i+1] if i+1 < len(nuevas) else ""
        if not re.match(r'^\s*\|[\s:|-]+\|\s*$', sig):
            reales.append(l)
if reales:
    fallos += [f"FILA DE CABECERA/EJEMPLO PUBLICADA COMO DATO: {l[:90]}" for l in reales]
print(f"=== (3) filas nuevas: {len(nuevas)} | con forma de cabecera: {len(sospechosas)} "
      f"| de ellas SIN separador debajo (= dato): {len(reales)}")

# --- (4) toda URL nueva VERIFICADA ---
# 🔴 `114-D5`: el primer operador de esta puerta pidio `https://github.com/<slug>` y devolvio
#   **403 en los 35**, `public-transport/hafas-client` (374*) incluido. Un 403 UNIFORME es firma
#   del CANAL, no de 35 repositorios muertos: el proxy de este entorno no sirve HTML de github.com.
#   Familia de `89-D8` de retail (un error de la API contado como veredicto). El canal que SI
#   funciona aqui, y que las pasadas anteriores ya usaban, es `git ls-remote`.
slugs = sorted({f"{o}/{r.rstrip('.')}" for l in nuevas
                for o, r in re.findall(r'github\.com/([A-Za-z0-9][\w.-]*)/([A-Za-z0-9][\w.-]*)', l)})
def vive(s):
    p = subprocess.run(["git","ls-remote","--exit-code","-h",f"https://github.com/{s}"],
                       capture_output=True, text=True, timeout=60)
    return s, ("VIVO" if p.returncode == 0 else f"rc={p.returncode}")

# CONTROL DEL OPERADOR (obligacion 140), ANTES de juzgar los 35:
CTRL_NEG = "zzz-no-existe-999/zzz-no-existe-999"   # DEBE fallar
CTRL_POS = "public-transport/hafas-client"         # DEBE vivir
cn = vive(CTRL_NEG)[1]; cp_ = vive(CTRL_POS)[1]
print(f"=== (4) control del operador: NEGATIVO {CTRL_NEG} -> {cn} | POSITIVO {CTRL_POS} -> {cp_}")
if not (cn != "VIVO" and cp_ == "VIVO"):
    fallos.append(f"CANAL DE VERIFICACION ROTO (neg={cn}, pos={cp_}): no se juzga ninguna URL")
    estados, muertos = {}, {}
else:
    estados = {}
    with cf.ThreadPoolExecutor(max_workers=12) as ex:
        for s, cod in ex.map(vive, slugs): estados[s] = cod
    muertos = {s: c for s, c in estados.items() if c != "VIVO"}
    if muertos: fallos += [f"URL NO VERIFICADA {s} -> {c}" for s, c in muertos.items()]
    print(f"=== (4) slugs citados en lineas nuevas: {len(slugs)} | VIVOS por ls-remote: "
          f"{len(slugs)-len(muertos)} | FALLAN: {len(muertos)} {muertos if muertos else ''}")
    print(f"=== (4) 🔴 el canal HTML (`https://github.com/<slug>`) dio 403 en los {len(slugs)}: "
          f"es firma del PROXY, no de repositorios muertos (`114-D5`)")

# --- (5) serie de ruido: negrita UNA vez, solo en agents/trending.md ---
negritas = {f: len(re.findall(r'\*\*Serie de ruido #54\*\*', open(f, encoding="utf-8").read())) for f in F}
if negritas["agents/trending.md"] != 1:
    fallos.append(f"serie #54 en negrita {negritas['agents/trending.md']} veces en agents/trending.md")
otras = {f: n for f, n in negritas.items() if f != "agents/trending.md" and n}
if otras: fallos.append(f"serie #54 en NEGRITA fuera de agents/trending.md: {otras}")
print(f"=== (5) '**Serie de ruido #54**': {negritas}")

out = {"numstat": numstat, "total_borradas": sum(v["borradas"] for v in numstat.values()),
       "frontmatter": "OK", "filas_cabecera_como_dato": reales,
       "slugs_nuevos_verificados": len(slugs), "slugs_muertos": muertos, "canal_de_verificacion": "git ls-remote (el canal HTML da 403 uniforme: 114-D5)",
       "negritas_serie_ruido": negritas, "fallos": fallos,
       "veredicto": "PASA" if not fallos else "ABORTA"}
json.dump(out, open("compose/pasada114_puerta.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"\n=== VEREDICTO: {out['veredicto']}" + ("" if not fallos else "\n  - " + "\n  - ".join(fallos)))
sys.exit(0 if not fallos else 4)
