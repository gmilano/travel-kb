#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasada 145 — `145-D1`: la PUERTA de `144-P1`. CERO RED.

El sobre de la 144 sello la poblacion como «las 3.134 filas entregables con slug» y la regla
R1^R2^R3, con R3 = `AUS` de clase143.py. El CODIGO, en cambio, construye `celdas142` con
`AUS_142` —el vocabulario INFLADO que `144-P1` existia para reemplazar— y recorre ESO:

    f142      = [r for r in filas if AUS_142.search(r["linea"])]
    celdas142 = [(r, s) for r in f142 for s in r["slugs"]]
    for r, s in celdas142:        # <-- R2 y R3 solo se aplican AQUI DENTRO

Por tanto toda celda que `AUS_143` ve y `AUS_142` no —`NO USAR`, `no leido`, `404 en las`,
`0 de N grafias`, `FICHERO SIN CONCESION`— NO PODIA entrar en la poblacion re-enumerada.
Este instrumento mide cuantas son y cuales.

Todo se copia LITERAL de pertenencia144.py.
"""
import re, sys, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs", "topics", "search", "features", "apps", "settings", "about",
           "pricing", "collections", "sponsors", "login", "marketplace"}
AUS_142 = re.compile(
    r"(sin\s+(archivo\s+de\s+)?licencia"
    r"|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
    r"|sin\s+concesi[oó]n"
    r"|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
    r"|no\s+(tiene|hay)\s+licencia"
    r"|SIN\s+ARCHIVO\s+DE\s+LICENCIA)", re.IGNORECASE)
AUS_143 = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b(?!\s+comercial)|'
                     r'Sin licencia\b(?!\s+comercial)|NO USAR|no le[ií]do|404 en las|'
                     r'0 de \d+ graf|FICHERO SIN CONCESI[OÓ]N', re.I)

def slugs_de(linea):
    out = []
    for owner, repo in SLUG.findall(linea):
        if owner.lower() in NO_REPO:
            continue
        if repo.endswith(".git"):
            repo = repo[:-4]
        out.append(f"{owner}/{repo}")
    return list(dict.fromkeys(out))

filas = []
for f in DELIV:
    for i, linea in enumerate(open(f, encoding="utf-8"), 1):
        if not linea.lstrip().startswith("|"):
            continue
        ss = slugs_de(linea)
        if not ss:
            continue
        filas.append({"f": f, "i": i, "slugs": ss, "linea": linea.rstrip()})

print("=== CONTROLES (misma ruta de codigo) ===")
ok = 0
c1 = len(filas) > 0
print(f"POS  hay filas entregables con slug: {len(filas)}            = {c1}  (esperado True)"); ok += int(c1)
# el gate se demuestra con una celda SINTETICA, antes de tocar datos
syn = "| x | [r](https://github.com/a/b) | 🔴 **NO USAR** |"
c2 = bool(AUS_143.search(syn)) and not AUS_142.search(syn)
print(f"POS  celda sintetica `NO USAR`: AUS_143 si, AUS_142 NO  = {c2}  (esperado True)"); ok += int(c2)
syn2 = "| x | [r](https://github.com/a/b) | **sin archivo de licencia** |"
c3 = bool(AUS_143.search(syn2)) and bool(AUS_142.search(syn2))
print(f"NEG  celda `sin archivo de licencia`: las DOS la ven    = {c3}  (esperado True)"); ok += int(c3)
syn3 = "| x | [r](https://github.com/a/b) | **MIT** limpia |"
c4 = (not AUS_143.search(syn3)) and (not AUS_142.search(syn3))
print(f"NEG  celda MIT limpia: ninguna la ve                    = {c4}  (esperado True)"); ok += int(c4)
print(f"CONTROLES: {ok}/4")
if not (c1 and c2):
    print("🔴 UN CONTROL POSITIVO NO PASA — no se publica numero"); sys.exit(1)
print()

# --- poblacion como la DESCRIBE el sobre de la 144: R1 ^ R2 ^ R3, sin puerta ---
sin_puerta = [(r, r["slugs"][0]) for r in filas
              if len(r["slugs"]) == 1 and AUS_143.search(r["linea"])]
# --- poblacion como la CORRE el codigo de la 144: con la puerta AUS_142 delante ---
f142 = [r for r in filas if AUS_142.search(r["linea"])]
celdas142 = [(r, s) for r in f142 for s in r["slugs"]]
con_puerta = [(r, s) for r, s in celdas142 if len(r["slugs"]) == 1 and AUS_143.search(r["linea"])]

print("=== `145-D1` MEDIDO: lo que la PUERTA dejo fuera ===")
print(f"   poblacion SIN puerta (R1^R2^R3, la regla SELLADA) : {len(sin_puerta)}")
print(f"   poblacion CON puerta (lo que el codigo corrio)    : {len(con_puerta)}   <-- el 205 publicado como 200")
ref_sin = {f"{r['f']}:{r['i']}|{s}" for r, s in sin_puerta}
ref_con = {f"{r['f']}:{r['i']}|{s}" for r, s in con_puerta}
invisibles = sorted(ref_sin - ref_con)
print(f"   celdas que la regla ADMITE y la puerta NEGO       : {len(invisibles)}")
print(f"   (control de contencion: CON ⊆ SIN = {ref_con <= ref_sin})")
print()

por_tok = collections.Counter()
mapa = {f"{r['f']}:{r['i']}|{s}": r["linea"] for r, s in sin_puerta}
for ref in invisibles:
    m = AUS_143.search(mapa[ref])
    por_tok[m.group(0).upper()] += 1
print("   que TOKEN de AUS_143 las admite (y AUS_142 no ve):")
for k, v in por_tok.most_common():
    print(f"      {k:28s} {v:4d}")
print()
print("=== LAS CELDAS INVISIBLES, CITADAS ===")
for ref in invisibles:
    f_i, s = ref.split("|")
    print(f"   {f_i:30s} {s}")
    print(f"      {mapa[ref].strip()[:185]}")
print()
slugs_sin = {s for _, s in sin_puerta}
slugs_con = {s for _, s in con_puerta}
print(f"=== SLUGS: sin puerta {len(slugs_sin)} · con puerta {len(slugs_con)} · "
      f"slugs que SOLO existen sin puerta: {len(slugs_sin - slugs_con)} ===")
for s in sorted(slugs_sin - slugs_con):
    print(f"   {s}")

json.dump({"controles": f"{ok}/4",
           "filas_con_slug": len(filas),
           "poblacion_sin_puerta": len(sin_puerta),
           "poblacion_con_puerta": len(con_puerta),
           "invisibles": len(invisibles),
           "contencion_con_en_sin": ref_con <= ref_sin,
           "por_token": dict(por_tok),
           "refs_invisibles": invisibles,
           "slugs_sin_puerta": len(slugs_sin),
           "slugs_con_puerta": len(slugs_con),
           "slugs_solo_sin_puerta": sorted(slugs_sin - slugs_con)},
          open("compose/code/p145-denominador/puerta145.json", "w"), indent=1, ensure_ascii=False)
