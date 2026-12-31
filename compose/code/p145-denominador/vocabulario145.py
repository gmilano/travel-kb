#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasada 145 — `145-D2`: los DOS vocabularios de ausencia son ciegos, cada uno a lo que ve
el otro, y la poblacion de `144-P1` es su INTERSECCION. CERO RED.

Descubierto por un CONTROL NEGATIVO de `puerta145.py` que fallo: se esperaba que
`sin archivo de licencia` la vieran las dos regex, y `AUS_143` NO la ve —porque `SIN LICENCIA\\b`
no casa con `sin ARCHIVO de licencia`, que es la grafia mas comun de esta KB.

    AUS_142 \\ AUS_143 : «sin archivo de licencia», «sin fichero de concesion», «no tiene licencia»
    AUS_143 \\ AUS_142 : «NO USAR», «no leido», «404 en las», «0 de N grafias»

Y la asimetria no es simetrica en SIGNIFICADO, que es lo que ninguna pasada ha separado:
`no leido` NO es una ausencia, es una AUSENCIA DE MEDICION. `NO USAR` es un VEREDICTO cuya
causa puede ser ausencia o puede ser PolyForm/propietario. Los dos estan dentro de un
vocabulario llamado «ausencia» y se han dividido por el durante tres pasadas.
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

# ---- las TRES clases que esta pasada propone, con frontera por la derecha ----
# A: el DUENO no concedio nada (ausencia de concesion de verdad)
A_AUSENCIA = re.compile(
    r"sin\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
    r"|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
    r"|sin\s+concesi[oó]n(?!\s+del\s+autor\s+\(modo)"
    r"|SIN\s+LICENCIA\b(?!\s+(?:comercial|de\s+patente|de\s+marca))"
    r"|Sin\s+licencia\b(?!\s+(?:comercial|de\s+patente|de\s+marca))"
    r"|no\s+(tiene|hay)\s+licencia\b"
    r"|FICHERO\s+SIN\s+CONCESI[OÓ]N"
    r"|404\s+en\s+las|0\s+de\s+\d+\s+graf", re.I)
# B: NO SE MIDIO (hueco de medicion de ESTA KB, no hecho del repo ajeno)
B_SIN_MEDIR = re.compile(r"no\s+le[ií]d[oa]|sin\s+medir|no\s+le[ií]da|blob\s+no\s+le[ií]do"
                         r"|sin\s+determinar", re.I)
# C: VEREDICTO operativo, cuya causa NO esta en el token
C_VEREDICTO = re.compile(r"NO\s+USAR|No\s+usar", re.I)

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
        if ss:
            filas.append({"f": f, "i": i, "slugs": ss, "linea": linea.rstrip()})

print("=== CONTROLES (misma ruta de codigo, ANTES del veredicto) ===")
ok, pos_ok = 0, True
pruebas = [
  ("POS", "| [r](https://github.com/a/b) | **sin archivo de licencia** |", "A", True),
  ("POS", "| [r](https://github.com/a/b) | 🔴 **SIN LICENCIA** |",          "A", True),
  ("NEG", "| [r](https://github.com/a/b) | **sin licencia comercial** |",   "A", False),
  ("NEG", "| [r](https://github.com/a/b) | MIT, sin licencia de patente |", "A", False),
  ("POS", "| [r](https://github.com/a/b) | MIT (insignia) | no leído |",    "B", True),
  ("NEG", "| [r](https://github.com/a/b) | **MIT** leída del fichero |",    "B", False),
  ("POS", "| [r](https://github.com/a/b) | 🔴 **No usar** |",               "C", True),
  ("NEG", "| [r](https://github.com/a/b) | **Apache-2.0** limpia |",        "C", False),
]
RX = {"A": A_AUSENCIA, "B": B_SIN_MEDIR, "C": C_VEREDICTO}
for tipo, txt, clase, esp in pruebas:
    got = bool(RX[clase].search(txt))
    bien = got == esp
    ok += int(bien)
    if tipo == "POS" and not bien:
        pos_ok = False
    print(f"{tipo}  clase {clase}  esperado={esp!s:5s} medido={got!s:5s} {'OK ' if bien else '🔴 '} {txt[:60]}")
print(f"CONTROLES: {ok}/8")
if not pos_ok:
    print("🔴 UN CONTROL POSITIVO NO PASA — no se publica numero"); sys.exit(1)
print()

def celdas(rx):
    return {f"{r['f']}:{r['i']}|{r['slugs'][0]}"
            for r in filas if len(r["slugs"]) == 1 and rx.search(r["linea"])}

S142, S143 = celdas(AUS_142), celdas(AUS_143)
print("=== `145-D2` MEDIDO: los dos vocabularios heredados ===")
print(f"   AUS_142 ^ R1 ^ R2              : {len(S142)}")
print(f"   AUS_143 ^ R1 ^ R2              : {len(S143)}")
print(f"   INTERSECCION (lo que corrio la 144 = su '205'): {len(S142 & S143)}")
print(f"   UNION                          : {len(S142 | S143)}")
print(f"   solo AUS_142 (ciego AUS_143)   : {len(S142 - S143)}")
print(f"   solo AUS_143 (ciego AUS_142)   : {len(S143 - S142)}")
print(f"   🔴 ¿uno contiene al otro?  142⊆143={S142 <= S143}  143⊆142={S143 <= S142}")
print()

mapa = {f"{r['f']}:{r['i']}|{r['slugs'][0]}": r["linea"] for r in filas if len(r["slugs"]) == 1}
print("   grafias que SOLO ve AUS_142 (las que la 144 conto como «no afirma ausencia»):")
cnt = collections.Counter()
for ref in S142 - S143:
    m = AUS_142.search(mapa[ref])
    cnt[m.group(0).lower()[:40]] += 1
for k, v in cnt.most_common(10):
    print(f"      {k:42s} {v:4d}")
print()

A, B, C = celdas(A_AUSENCIA), celdas(B_SIN_MEDIR), celdas(C_VEREDICTO)
print("=== LAS TRES CLASES QUE ESTA PASADA SEPARA ===")
print(f"   A — AUSENCIA de concesion (el dueno no concedio) : {len(A)}")
print(f"   B — SIN MEDIR (hueco de ESTA KB, no del repo)    : {len(B)}")
print(f"   C — VEREDICTO «no usar» (causa no esta en el token): {len(C)}")
print(f"   A ^ B (celda que dice las dos cosas)             : {len(A & B)}")
print(f"   B \\ A — SIN MEDIR y NINGUNA ausencia afirmada    : {len(B - A)}   🔴 estas NO son ausencias")
print(f"   C \\ A — veredicto SIN ausencia afirmada          : {len(C - A)}")
print()
print("=== LAS CELDAS `SIN MEDIR` QUE NO AFIRMAN NINGUNA AUSENCIA, CITADAS ===")
for ref in sorted(B - A):
    f_i, s = ref.split("|")
    print(f"   {f_i:30s} {s}")
    print(f"      {mapa[ref].strip()[:175]}")

json.dump({"controles": f"{ok}/8",
           "n_142": len(S142), "n_143": len(S143),
           "interseccion": len(S142 & S143), "union": len(S142 | S143),
           "solo_142": len(S142 - S143), "solo_143": len(S143 - S142),
           "contiene_142_en_143": S142 <= S143, "contiene_143_en_142": S143 <= S142,
           "grafias_solo_142": dict(cnt),
           "clase_A_ausencia": len(A), "clase_B_sin_medir": len(B), "clase_C_veredicto": len(C),
           "A_y_B": len(A & B), "B_sin_A": sorted(B - A), "C_sin_A": sorted(C - A),
           "refs_solo_142": sorted(S142 - S143), "refs_solo_143": sorted(S143 - S142)},
          open("compose/code/p145-denominador/vocabulario145.json", "w"), indent=1, ensure_ascii=False)
