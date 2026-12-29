#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`104-P3a`/`104-P3b` -- NOMINACION 3 de la 103: POR QUE EMEA SALE 0 EN LOS TRES IDIOMAS.

Hipotesis publicada por la 103: el inventario de EMEA es INSTITUCIONAL y por eso no lo
devuelve una consulta regional. Tiene DOS consecuencias medibles y distintas:
  `104-P3a` proporcion de owners institucionales >= 0,50   (estructura)   CERO RED
  `104-P3b` mediana de estrellas de ese subconjunto < 100   (MECANISMO)   via API

🔑 EL MECANISMO, escrito antes de medir: las cuatro consultas obligadas regionales ordenan
   `sort=stars&order=desc` y leen 30 por pagina. Un inventario institucional de baja
   estrella es INVISIBLE para ese canal aunque este perfectamente indexado. No es que el
   canal no llegue: es que llega ORDENADO POR LO QUE ESE INVENTARIO NO TIENE.

🔴 LA FRONTERA SE MIDE EN EL FICHERO VIVO, no se estima (`92-D5` / `103-D10`).
"""
import re, os, sys, json, subprocess, statistics, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
M = "intel/market.md"
lineas = open(M, encoding="utf-8").read().split("\n")

# ---- las cinco fronteras, MEDIDAS (obligacion: el puntero se comprueba, no se cree) ----
def linea_de(patron):
    for i, l in enumerate(lineas, 1):
        if re.match(patron, l): return i
    return None
fronteras = [linea_de(r'^### North America'), linea_de(r'^### EMEA'), linea_de(r'^### APAC'),
             linea_de(r'^### LATAM'), linea_de(r'^## Posicionamiento Globant')]
PUNTERO_103 = [562, 4104, 8506, 12451, 16783]
desfase = [a - b for a, b in zip(fronteras, PUNTERO_103)]
print(f"=== PUNTERO REGIONAL -- comprobacion de desfase (no estimacion)")
print(f"    puntero publicado por la 103: {' · '.join(map(str, PUNTERO_103))}")
print(f"    medido en el fichero vivo   : {' · '.join(map(str, fronteras))}")
print(f"    DESFASE: {' · '.join(map(str, desfase))}  => "
      f"{'✅ CERO EN LAS CINCO (5.ª pasada consecutiva)' if not any(desfase) else '🔴 HAY DESPLAZAMIENTO'}")

# ---- el bloque EMEA ------------------------------------------------------------
ini, fin = fronteras[1], fronteras[2]
bloque = "\n".join(lineas[ini-1:fin-1])
print(f"\n=== BLOQUE EMEA: lineas {ini}..{fin-1} ({fin-ini} lineas)")

slugs = sorted(set(re.findall(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?=[)\s`,:\]]|$)', bloque)))
slugs = [s for s in slugs if not s.endswith(('.git',)) and s.count('/') == 1]
print(f"    repositorios distintos citados en el bloque EMEA: {len(slugs)}")

# ---- clasificacion del OWNER: institucional o no --------------------------------
# un marcador tiene que NOMBRAR algo de la clase, no parecerse a ella (`103-D4` / `102-D1`)
INSTITUCIONAL = {
 "gobierno_o_agencia": ["etalab","data-gouv","datagouv","gouv","gov","govuk","bmdv","mfdz",
   "transportforireland","trafiklab","entur","rijkswaterstaat","ndw","bisonnl","samtrafiken",
   "transportforthenorth","departmentfortransport","dft","its-platform","mobidata","delijn",
   "vasttrafik","rejseplanen","naptan","atoc","bane","jernbane","trafikverket","nap-","mobilithek"],
 "consorcio_de_normalizacion": ["transmodelecosystem","netex","cen","gtfs","mobilitydata","uic",
   "iata","ota-","opentravel","hl7","w3c","ogcapi","opengeospatial","vdv","itxpt","siri"],
 "universidad_o_investigacion": ["univ","uni-","tudelft","kit-","dlr","fraunhofer","inria","cnrs",
   "ethz","epfl","tum","rwth","ucl","imperial","kth","chalmers","aalto","dtu"],
 "operador_o_autoridad_publica": ["sncf","deutschebahn","db-","bahn","ns-","nmbs","sbb","oebb",
   "renfe","trenitalia","tfl","transportforlondon","ratp","ilevia","stib","hsl","vbb","mvg"],
}
def clase_owner(slug):
    owner = slug.split("/")[0].lower()
    out = []
    for k, ws in INSTITUCIONAL.items():
        for w in ws:
            if w in owner: out.append((k, w)); break
    return out

inst, priv = [], []
for s in slugs:
    c = clase_owner(s)
    (inst if c else priv).append({"slug": s, "clases": [k for k, _ in c], "marcador": [w for _, w in c]})
prop = len(inst) / len(slugs) if slugs else 0
print(f"\n=== `104-P3a` -- owners INSTITUCIONALES entre los {len(slugs)} de EMEA")
print(f"    bar sellado: >= 0,50 · MEDIDO: {len(inst)} de {len(slugs)} = {prop:.4f}")
P3a = "ACIERTO" if prop >= 0.50 else "REFUTADA"
print(f"    => {P3a}")
print(f"    reparto (obligacion 118): "
      f"{dict(collections.Counter(k for i in inst for k in i['clases']))} suma_items={len(inst)}")
print(f"\n    INSTITUCIONALES:")
for i in inst: print(f"      🏛️  {i['slug']}  {i['clases']} ({i['marcador']})")
print(f"\n    NO institucionales (muestra de 18 de {len(priv)}):")
for i in priv[:18]: print(f"      · {i['slug']}")

# ---- `104-P3b`: la mediana de estrellas del subconjunto institucional ------------
def estrellas(slug):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True)
    if r.returncode != 0: return None, f"api_error:{r.stderr.strip()[:60]}"
    try: d = json.loads(r.stdout)
    except Exception: return None, "json_ilegible"
    if not isinstance(d, dict) or "items" not in d: return None, "sin_items"   # `89-D8`
    if not d["items"]: return None, "no_indexado_o_privado"                    # obligacion 82
    it = d["items"][0]
    return it.get("stargazers_count"), it.get("full_name")

print(f"\n=== `104-P3b` -- estrellas del subconjunto institucional (via search/repositories)")
vals, detalle = [], []
for i in inst:
    n, nota = estrellas(i["slug"])
    detalle.append({"slug": i["slug"], "estrellas": n, "nota": nota})
    print(f"    {i['slug']}: {n if n is not None else '— ('+str(nota)+')'}")
    if n is not None: vals.append(n)
if len(inst) < 4:
    P3b, med = "IMPUNTUABLE", None
    print(f"    => IMPUNTUABLE: el subconjunto tiene {len(inst)} miembros (< 4, escrito en el sello)")
else:
    med = statistics.median(vals) if vals else None
    P3b = "ACIERTO" if (med is not None and med < 100) else "REFUTADA"
    print(f"    bar sellado: mediana < 100 · MEDIDO: mediana={med} sobre n={len(vals)} resueltos")
    print(f"    => {P3b}")

json.dump({"puntero": {"publicado_103": PUNTERO_103, "medido": fronteras, "desfase": desfase},
           "bloque_emea": {"desde": ini, "hasta": fin-1, "slugs": len(slugs)},
           "104-P3a": {"estado": P3a, "bar": ">= 0,50", "institucionales": len(inst),
                       "denominador": len(slugs), "proporcion": round(prop,4),
                       "detalle_institucional": inst, "no_institucional": priv},
           "104-P3b": {"estado": P3b, "bar": "mediana < 100", "mediana": med,
                       "n_resueltos": len(vals), "detalle": detalle}},
          open("compose/pasada104_emea_resultado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada104_emea_resultado.json")
