#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`113-M1`: la sonda desnuda se mide por PRECISION, pero su fallo mas caro es de RECALL.
Comprueba si repositorios de dominio que ESTA KB YA PUBLICA para uno de los doce formatos
aparecen o no entre las 30 fichas de su propia aguja. CERO RED."""
import json, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
RX = re.compile(r'github\.com/([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?/[A-Za-z0-9._-]+)')
corpus = {}
for f in CONT:
    for m in RX.finditer(open(f, encoding="utf-8").read()):
        corpus.setdefault(m.group(1).rstrip('.,);:').lower(), set()).add(f)
print(f"=== corpus: {len(corpus)} slugs distintos en los 8 ficheros")

cru = json.load(open("compose/pasada113_agujas12_crudo.json", encoding="utf-8"))
E = json.load(open("compose/pasada113_etiquetas.json", encoding="utf-8"))["por_aguja"]

# --- (1) NOVEDAD: de los 88 positivos, cuantos NO estaban en el corpus
nuevos, ya = {}, {}
for t, r in E.items():
    nu = [s for s in r["slugs_positivos"] if s.lower() not in corpus]
    yq = [s for s in r["slugs_positivos"] if s.lower() in corpus]
    if nu: nuevos[t] = nu
    if yq: ya[t] = yq
tn = len({s for v in nuevos.values() for s in v})
ty = len({s for v in ya.values() for s in v})
print(f"\n=== `113-P1d` NOVEDAD: {tn} slugs positivos NUEVOS, {ty} ya en el corpus")
for t in E:
    if t in nuevos: print(f"    {t:<14} {len(nuevos[t]):>2} nuevos / {len(ya.get(t,[])):>2} ya")

# --- (2) 🥇 EL CONTRAEJEMPLO DE RECALL: repos del corpus que implementan el formato de su
#         propia aguja y que la aguja NO devuelve
print("\n=== `113-M1` CONTRAEJEMPLO DE RECALL: lo que la aguja NO trae y la KB YA tiene")
casos = []
for t, v in cru["por_termino"].items():
    devueltos = {f["slug"].lower() for f in v["fichas"]}
    # repos del corpus cuyo NOMBRE contiene el token de la aguja => candidatos a miembro del estrato
    tok = t.lower()
    en_corpus = sorted(s for s in corpus if tok in s.split("/")[-1].lower())
    perdidos = [s for s in en_corpus if s not in devueltos]
    if perdidos:
        casos.append((t, en_corpus, perdidos))
        print(f"    aguja `{t}`: {len(en_corpus)} slugs del corpus llevan el token en su nombre, "
              f"la aguja devuelve {len(en_corpus)-len(perdidos)}")
        for s in perdidos[:6]:
            print(f"       🔴 NO devuelto: {s}   (publicado en: {', '.join(sorted(corpus[s]))})")
json.dump({"corpus_slugs": len(corpus), "positivos_nuevos": tn, "positivos_ya_en_corpus": ty,
  "nuevos_por_aguja": nuevos, "ya_por_aguja": ya,
  "113-M1_recall": [{"aguja": t, "en_corpus_con_el_token": c, "no_devueltos": p} for t, c, p in casos]},
 open("compose/pasada113_recall.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
