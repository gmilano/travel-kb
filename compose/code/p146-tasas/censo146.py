#!/usr/bin/env python3
"""Pasada 146 - CENSO PRE-SELLO. CERO RED.
Regla heredada de la 139: contar la poblacion ANTES de sellar el bar es parte del
sello, no un preliminar. No emite veredictos: solo tamanos de poblacion.
"""
import json, re, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)

ENTREGABLES = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
OCHO = ENTREGABLES + ["agents/trending.md", "repos/trending.md",
                      "intel/market.md", "intel/trends.md", "compose/patterns.md"]

SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
# una tasa que DEPENDE de un denominador: "N de M", "N/M", "X %" junto a un "de M"
RATE = re.compile(r"(\d[\d.]*)\s*(?:de|/)\s*(\d[\d.]*)")
PCT  = re.compile(r"(\d{1,3}(?:[.,]\d+)?)\s*%")

out = {"controles": [], "notas": []}

def ctl(nombre, ok, detalle=""):
    out["controles"].append({"control": nombre, "ok": bool(ok), "detalle": detalle})
    return ok

# --- control 1: los ocho ficheros existen y se leen ---
lineas = {}
for f in OCHO:
    with open(f, encoding="utf-8") as fh:
        lineas[f] = fh.read().split("\n")
ctl("los 8 ficheros se leen", all(len(v) > 10 for v in lineas.values()),
    json.dumps({f: len(v) for f, v in lineas.items()}))

# --- control 2 (POSITIVO, leccion de retail 89-D2): una linea conocida se resuelve ---
prueba = lineas["agents/top.md"][8090 - 1] if len(lineas["agents/top.md"]) >= 8090 else ""
ctl("control POSITIVO: agents/top.md:8090 trae >=2 slugs",
    len({f"{o}/{r}" for o, r in SLUG.findall(prueba)}) >= 2,
    prueba.strip()[:150])

# --- control 3 (NEGATIVO): una linea de frontmatter no trae slug ---
ctl("control NEGATIVO: la linea 2 no trae slug",
    len(SLUG.findall(lineas["agents/top.md"][1])) == 0, lineas["agents/top.md"][1])

# --- A. las 26 lineas de denominador145.json: cuantas traen tasa dependiente de denominador ---
d145 = json.load(open("compose/code/p145-denominador/denominador145.json"))
refs26 = d145["lineas_145_P3"]
clase = {"A_tasa_con_denominador": [], "B_solo_recuento": [], "C_ninguno": []}
for ref in refs26:
    f, i = ref.rsplit(":", 1)
    txt = lineas[f][int(i) - 1] if len(lineas[f]) >= int(i) else ""
    tiene_rate = bool(RATE.search(txt))
    tiene_pct = bool(PCT.search(txt))
    if tiene_rate or tiene_pct:
        clase["A_tasa_con_denominador"].append({"ref": ref, "texto": txt.strip()[:220],
                                                "pares": RATE.findall(txt), "pct": PCT.findall(txt)})
    elif re.search(r"\d", txt):
        clase["B_solo_recuento"].append({"ref": ref, "texto": txt.strip()[:220]})
    else:
        clase["C_ninguno"].append({"ref": ref, "texto": txt.strip()[:220]})
out["A26"] = {k: len(v) for k, v in clase.items()}
out["A26_detalle"] = clase
ctl("las 26 refs se clasifican sin residuo",
    sum(len(v) for v in clase.values()) == 26, str(out["A26"]))

# --- B. poblacion de FILAS AMBIGUAS: filas de tabla con >=2 slugs distintos ---
amb = []
for f in ENTREGABLES:
    for n, txt in enumerate(lineas[f], 1):
        if not txt.lstrip().startswith("|"):
            continue
        s = {f"{o}/{r}" for o, r in SLUG.findall(txt)}
        if len(s) >= 2:
            amb.append({"ref": f"{f}:{n}", "slugs": sorted(s), "n": len(s)})
out["filas_ambiguas"] = len(amb)
out["filas_ambiguas_detalle"] = amb
# la nominacion 4 de la 145 dice "las 11 filas que R2 excluye"
out["notas"].append(f"la nominacion 4 de la 145 habla de 11 filas; el censo mide {len(amb)} filas de tabla con >=2 slugs en los tres entregables")

# --- C. poblacion total de slugs publicados (para la cota iberoamericana) ---
todos = {}
for f in OCHO:
    for n, txt in enumerate(lineas[f], 1):
        for o, r in SLUG.findall(txt):
            todos.setdefault(f"{o}/{r}", []).append(f"{f}:{n}")
en_fila = {}
for f in ENTREGABLES:
    for n, txt in enumerate(lineas[f], 1):
        if txt.lstrip().startswith("|"):
            for o, r in SLUG.findall(txt):
                en_fila.setdefault(f"{o}/{r}", []).append(f"{f}:{n}")
out["slugs_distintos_8_ficheros"] = len(todos)
out["slugs_en_fila_de_tabla_entregables"] = len(en_fila)

# --- D. la clase SIN MEDIR de la 145 ---
v145 = json.load(open("compose/code/p145-denominador/vocabulario145.json"))
sm = sorted({x.split("|")[1] for x in v145["B_sin_A"]})
out["sin_medir_celdas"] = len(v145["B_sin_A"])
out["sin_medir_slugs_distintos"] = len(sm)
out["sin_medir_slugs"] = sm
out["denominador_A"] = v145["clase_A_ausencia"]

ok = sum(1 for c in out["controles"] if c["ok"])
out["controles_resumen"] = f"{ok}/{len(out['controles'])}"
json.dump(out, open("compose/code/p146-tasas/censo146.json", "w"), ensure_ascii=False, indent=1)

print(f"=== CENSO PRE-SELLO pasada 146 === controles {out['controles_resumen']}")
for c in out["controles"]:
    print(("  OK   " if c["ok"] else "  FALLA") + f" {c['control']}  {c['detalle'][:110]}")
print()
print(f"A. las 26 refs de la 145        : {out['A26']}")
print(f"B. filas de tabla con >=2 slugs : {out['filas_ambiguas']}   (la nominacion dice 11)")
print(f"C. slugs distintos en 8 ficheros: {out['slugs_distintos_8_ficheros']}")
print(f"   slugs en FILA de entregables : {out['slugs_en_fila_de_tabla_entregables']}")
print(f"D. SIN MEDIR: {out['sin_medir_celdas']} celdas / {out['sin_medir_slugs_distintos']} slugs distintos")
print(f"   denominador clase A (ausencia): {out['denominador_A']}")
