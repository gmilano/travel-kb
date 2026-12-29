#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nominacion 2 de la 104 -- pasada 105 (travel). CERO RED (usa cifras YA PUBLICADAS).

LA GUARDIA DE CONCESION VACIA, APLICADA AL CORPUS ENTERO.
`Patron 148` quedo medido sobre 23 ficheros del estrato de datos (1 vacio, 4,3 %).
Aqui se aplica a TODAS las concesiones que esta KB publica CON BYTES Y HUELLA.

🔴 OBLIGACION 118: extractor ESTRICTO y extractor ANCHO, los dos, con su suma.
🔴 `105-M2`: la guardia tiene un falso positivo CONOCIDO antes de correr (valhalla, puntero).
"""
import re, json, os, collections
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(RAIZ)
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
PERMISIVAS = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense",
              "MIT (zh)","Apache-2.0 (zh)","BSD-3","BSD-2"}
GUARDIA_B = 900

ESTRICTO = re.compile(r'\*\*([A-Za-z0-9][\w.\-()+ ]{1,28}?)\*\*\s*·\s*([\d.,]+)\s*B\s*·\s*`([0-9a-f]{12})`\s*·\s*`([^`]+)`')
# ANCHO: familia y bytes y huella en la MISMA linea, en cualquier orden y con cualquier separador
# 🔴 `105-D2`, MI DEFECTO: este regex era r'([\d.,]{2,9})\s*B\b' y NO admitia el
#    ESPACIO como separador de millares. El corpus usa DOS: `.` (2.915 veces) y ` ` (120).
#    `11 351 B` casaba como `351` => 65 filas inventadas por debajo de la guardia y una
#    REFUTACION que era mia, no de la KB. Censo de separadores antes de arreglar, no despues.
ANCHO_B = re.compile(r'(?<![\d.])(\d{1,3}(?:[. ]\d{3})+|\d+)\s*B\b')
ANCHO_H = re.compile(r'`([0-9a-f]{12})`')
FAM = re.compile(r'\b(MIT|Apache-2\.0|BSD-3-Clause|BSD-2-Clause|ISC|Unlicense|MPL-2\.0|'
                 r'GPL-3\.0|GPL-2\.0|AGPL-3\.0|LGPL(?:-3\.0|-2\.1)?|EUPL(?:-1\.2)?|CC0|'
                 r'CC-BY(?:-4\.0|-NC|-SA)?|OSL-3\.0|AFL-3\.0|PolyForm[\w ]*)\b')

def num(s): return int(s.replace(".", "").replace(",", "").replace(" ", ""))

est, anc = [], []
for f in CONT:
    for ln, linea in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
        for fam, b, h, ruta in ESTRICTO.findall(linea):
            est.append({"f": f, "linea": ln, "familia": fam, "bytes": num(b), "huella": h, "ruta": ruta})
        hs, bs = ANCHO_H.findall(linea), ANCHO_B.findall(linea)
        if hs and bs:
            fams = FAM.findall(linea)
            if fams:
                slug = re.search(r'github\.com/([A-Za-z0-9][\w.\-]*/[\w.\-]+)', linea)
                anc.append({"f": f, "linea": ln, "familia": fams[0], "bytes": num(bs[0]),
                            "huella": hs[0], "slug": slug.group(1) if slug else None,
                            "texto": linea.strip()[:150]})

print(f"=== DENOMINADORES (obligacion 118)")
print(f"    extractor ESTRICTO (familia · N B · huella · ruta) ... {len(est)} filas")
print(f"    extractor ANCHO (familia + bytes + huella en linea) .. {len(anc)} filas")
def rep(lst):
    c = collections.Counter(x["familia"] for x in lst)
    return dict(c.most_common()), sum(c.values())
r1, s1 = rep(est); r2, s2 = rep(anc)
print(f"    reparto ESTRICTO: {r1} suma={s1}")
print(f"    reparto ANCHO por familia (top): {dict(list(r2.items())[:12])} suma={s2}")

for nombre, lst in (("ESTRICTO", est), ("ANCHO", anc)):
    perm = [x for x in lst if x["familia"] in PERMISIVAS]
    bajo = [x for x in perm if x["bytes"] < GUARDIA_B]
    p = len(bajo)/len(perm) if perm else 0.0
    print(f"\n=== `105-P2a` con el extractor {nombre}")
    print(f"    concesiones PERMISIVAS con bytes y huella: {len(perm)}")
    print(f"    por debajo de la guardia ({GUARDIA_B} B): {len(bajo)}  ⇒  proporcion {p:.4f}")
    print(f"    bar sellado: <= 0,043 (= 1 de 23, lo que la 104 midio)  ⇒  "
          f"{'ACIERTO' if p <= 0.043 else 'REFUTADA'}")
    for x in sorted(bajo, key=lambda y: y["bytes"]):
        print(f"      ⚠️ {x['bytes']} B · `{x['huella']}` · {x['familia']} · "
              f"{x.get('slug') or x.get('ruta')}  ({x['f']}:{x['linea']})")
    if nombre == "ANCHO":
        P2a_est = "ACIERTO" if p <= 0.043 else "REFUTADA"; bajo_a, perm_a, p_a = bajo, perm, p

# --- el minimo y el maximo publicados, para ver si la guardia esta bien puesta ---
perm_a_ord = sorted(perm_a, key=lambda y: y["bytes"])
print(f"\n=== FIRMA DE TAMANYO del estrato permisivo publicado (n={len(perm_a)})")
print(f"    minimo: {perm_a_ord[0]['bytes']} B ({perm_a_ord[0].get('slug')})")
print(f"    maximo: {perm_a_ord[-1]['bytes']} B ({perm_a_ord[-1].get('slug')})")
import statistics
print(f"    mediana: {statistics.median(x['bytes'] for x in perm_a)} B")

json.dump({"denominador_estricto": len(est), "denominador_ancho": len(anc),
           "reparto_estricto": r1, "reparto_ancho": r2,
           "105-P2a": {"bar": "<= 0.043", "medido_ancho": round(p_a,4),
                       "permisivas_ancho": len(perm_a), "bajo_guardia": len(bajo_a),
                       "estado": P2a_est, "detalle": bajo_a},
           "firma_tamanyo": {"min": perm_a_ord[0]["bytes"], "max": perm_a_ord[-1]["bytes"],
                             "mediana": statistics.median(x["bytes"] for x in perm_a)}},
          open("compose/pasada105_guardia_corpus.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada105_guardia_corpus.json")
