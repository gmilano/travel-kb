#!/usr/bin/env python3 -I
"""Objetivos de lectura de la 115. CERO RED.
 - `nuevos`         : slugs de las 252 fichas que NO estan entre los 1942 del corpus (115-P1c)
 - `puentes`        : finalistas del censo de `115-P2a`
 - `muestra_corpus` : muestra del corpus para hallar el cubo NO RESUELTO de `115-P3a`"""
import json, os, re, random
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')
corpus = set()
for f in FICHEROS:
    for o, r in RE_SLUG.findall(open(f, encoding="utf-8").read()):
        corpus.add(f"{o}/{r.rstrip('.')}")
corpus_min = {s.lower() for s in corpus}
assert len(corpus) == 1942, f"el corpus mide {len(corpus)}, el sobre sello 1942"

et = json.load(open("compose/pasada115_etiquetas.json", encoding="utf-8"))["por_aguja"]
crudo = json.load(open("compose/pasada115_agujas10_crudo.json", encoding="utf-8"))["por_termino"]
# SOLO los POSITIVOS de dominio son candidatos a fila (nada de padding: 89-M5 de retail)
positivos = {s for v in et.values() for s in v["slugs_positivos"]}
nuevos = sorted(s for s in positivos if s.lower() not in corpus_min)
ya = sorted(s for s in positivos if s.lower() in corpus_min)

censo = json.load(open("compose/pasada115_censo_puentes_crudo.json", encoding="utf-8"))["por_norma"]
puentes = sorted({c["slug"] for n, v in censo.items() if n != "XXTEX"
                  for c in v["candidatos"][:8]})

rnd = random.Random(115)                       # semilla FIJA y declarada: reproducible
muestra = sorted(rnd.sample(sorted(corpus), 150))

out = {"nuevos": nuevos, "ya_en_corpus": ya, "puentes": puentes, "muestra_corpus": muestra,
       "corpus": len(corpus), "positivos_de_dominio": len(positivos),
       "semilla": 115,
       "nota": ("solo los POSITIVOS de dominio entran como candidatos a fila; los ADYACENTES "
                "(85 fichas: AIXM 29, OCPI 30, ARINC 26) NO se publican como filas de travel "
                "aunque tengan concesion verificada -- padding con licencia sigue siendo padding.")}
json.dump(out, open("compose/pasada115_objetivos.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"corpus={len(corpus)} positivos_de_dominio={len(positivos)}")
print(f"  NUEVOS (no en corpus) : {len(nuevos)}")
print(f"  ya en el corpus       : {len(ya)}")
print(f"  puentes (censo P2)    : {len(puentes)}")
print(f"  muestra_corpus        : {len(muestra)} (semilla 115)")
print(f"\nnuevos: {nuevos}")
