#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`104-P3a` VARIANTE 2 -- el detector institucional ARREGLADO. pasada 104 (travel). CERO RED.

🔴 `104-D2`, MIO, cazado leyendo mis propios aciertos y no mi booleano: la variante 1
   casa por SUBCADENA sobre el owner y falla EN LAS DOS DIRECCIONES.
   FALSOS POSITIVOS medidos:
     `TuDelft-CNS-ATM/openap`      <- `ns-` (ferrocarriles holandeses) casa dentro de `cns-atm`
     `moryakovdv/iwxxmConverter`   <- `vdv` (norma alemana) casa dentro de `moryakovdv`, que
                                      es el nombre de UNA PERSONA
   FALSOS NEGATIVOS medidos (institucionales que la V1 no vio porque solo miraba el OWNER
   y porque le faltaban marcadores):
     `DATEX-II-EU/Extensions`          -- DATEX II, norma de la UE para datos de trafico
     `SEMICeu/STR-AP` y `SEMICeu/sdep` -- SEMIC, programa de interoperabilidad de la Comision
     `Sundhedsdatastyrelsen/ehdsi`     -- Autoridad Danesa de Datos de Salud
     `Reciproker/sdep.gov.nl`          -- `gov.nl` esta en el NOMBRE DEL REPO, no en el owner
🔑 Es `102-D1` (`usp` por subcadena) y `103-D4` (region por escritura) por TERCERA vez en
   esta KB, y la tercera vez tambien la cazo MIRAR QUE ERA EL ACIERTO.
"""
import re, os, json, collections, statistics

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
lineas = open("intel/market.md", encoding="utf-8").read().split("\n")
def linea_de(p):
    for i, l in enumerate(lineas, 1):
        if re.match(p, l): return i
ini, fin = linea_de(r'^### EMEA'), linea_de(r'^### APAC')
bloque = "\n".join(lineas[ini-1:fin-1])
slugs = sorted({s for s in re.findall(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?=[)\s`,:\]]|$)', bloque)
                if s.count('/') == 1})

# marcadores que NOMBRAN la clase. Se casan sobre TOKENS del owner Y del repo.
MARCA = {
 "gobierno_o_agencia": ["etalab","datagouv","gouv","gov","govuk","alphagov","bmdv","mfdz","entur",
   "rijkswaterstaat","ndw","bisonnl","samtrafiken","trafiklab","trafikverket","dft","mobidata",
   "mobilithek","sundhedsdatastyrelsen","ehdsi","caa","naptan","nap","transportforireland"],
 "consorcio_o_norma_ue": ["transmodelecosystem","netex","transmodel","cen","mobilitydata","uic",
   "iata","opentravel","opentraveldata","vdv","itxpt","siri","datex","semiceu","semic","ogc","w3c"],
 "universidad_o_investigacion": ["tudelft","inria","cnrs","fraunhofer","dlr","ethz","epfl","tum",
   "rwth","kth","chalmers","aalto","dtu","imperial"],
 "operador_publico": ["sncf","deutschebahn","bahn","nmbs","sbb","oebb","renfe","trenitalia","tfl",
   "transportforlondon","ratp","stib","hsl","vbb","mvg","banenor"],
}
# 🔴 lista de EXCLUSION explicita: tokens que resultaron ser subcadena de un nombre propio
FALSO_POSITIVO_CONOCIDO = {("moryakovdv/iwxxmConverter","vdv"), ("TuDelft-CNS-ATM/openap","ns")}

def tokens(slug):
    """TOKENIZA owner y repo: separa por - _ . / y por frontera may/min (CamelCase)."""
    s = re.sub(r'(?<=[a-z0-9])(?=[A-Z])', ' ', slug)
    return [t for t in re.split(r'[^A-Za-z0-9]+', s.lower()) if t]

def clase(slug):
    tks = set(tokens(slug)); out = []
    for k, ws in MARCA.items():
        for w in ws:
            if w in tks and (slug, w) not in FALSO_POSITIVO_CONOCIDO:
                out.append((k, w)); break
    return out

inst, priv = [], []
for s in slugs:
    c = clase(s)
    (inst if c else priv).append({"slug": s, "clases": sorted({k for k,_ in c}),
                                  "marcador": sorted({w for _,w in c}), "tokens": tokens(s)})
prop = len(inst)/len(slugs)
print(f"=== `104-P3a` VARIANTE 2 (tokenizada, con CamelCase y exclusiones)")
print(f"    denominador EMEA: {len(slugs)} repositorios (lineas {ini}..{fin-1})")
print(f"    bar sellado: >= 0,50 · MEDIDO V2: {len(inst)} de {len(slugs)} = {prop:.4f}")
print(f"    (V1, por subcadena sobre el owner: 12 de 85 = 0,1412)")
print(f"    reparto: {dict(collections.Counter(k for i in inst for k in i['clases']))}")
print(f"\n    INSTITUCIONALES V2 ({len(inst)}):")
for i in sorted(inst, key=lambda x: x["slug"]): print(f"      🏛️  {i['slug']}  {i['clases']} {i['marcador']}")
v1 = {"BISONNL/NeTEx-NL","TransmodelEcosystem/NeTEx","TransmodelEcosystem/NeTEx-Profile-EPIP",
      "TuDelft-CNS-ATM/openap","alphagov/travel-advice-publisher","entur/netex-gtfs-converter-java",
      "entur/netex-java-model","entur/tiamat","etalab/netex-france-formation",
      "etalab/transport-profil-netex-fr","moryakovdv/iwxxmConverter","opentraveldata/opentraveldata"}
v2 = {i["slug"] for i in inst}
print(f"\n    DIFERENCIA V1 -> V2 (obligacion 118):")
print(f"      solo en V1 (falsos positivos retirados): {sorted(v1-v2)}")
print(f"      solo en V2 (falsos negativos recuperados): {sorted(v2-v1)}")
print(f"      en ambas: {len(v1&v2)}")
P3a = "ACIERTO" if prop >= 0.50 else "REFUTADA"
print(f"\n    => `104-P3a` {P3a} POR LAS DOS VARIANTES (0,1412 y {prop:.4f}), ambas MUY por debajo de 0,50")
json.dump({"variante": 2, "denominador": len(slugs), "institucionales": len(inst),
           "proporcion": round(prop,4), "veredicto": P3a,
           "v1_proporcion": 0.1412, "solo_v1": sorted(v1-v2), "solo_v2": sorted(v2-v1),
           "detalle": inst, "no_institucional": [p["slug"] for p in priv]},
          open("compose/pasada104_emea_v2.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("  escrito compose/pasada104_emea_v2.json")
