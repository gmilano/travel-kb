# -*- coding: utf-8 -*-
"""151-P1: regresiones de v4 contra v2 Y v3, con la definicion SELLADA en el sobre.
Regresa si v4 devuelve no-resuelto donde v2 o v3 resolvieron, o si cambia una familia
resuelta por OTRA distinta. Las que solo PIERDEN LA VERSION se cuentan aparte y se
IMPRIMEN, porque 150-D4 ya dijo que una familia sin version es una celda a medias."""
import sys, re
NORES = ("SIN_FAMILIA", "SIN-CONCESION", "NINGUNA", "sin cuerpo")
def resuelto(v): return v and not any(v.startswith(x) or x in v for x in NORES)
def base(v):
    v = v.strip()
    for b in ("AGPL","LGPL","GPL","Apache","BSD","MPL","EPL","OSL","AFL","CDDL","ISC",
              "Unlicense","EUPL","Etalab","Elastic","ODbL","CC0","CC","MIT","SSPL","BSL",
              "PolyForm","Zlib","WTFPL","Creative Commons"):
        if re.search(r"\b"+re.escape(b), v, re.I):
            return "CC" if b in ("Creative Commons","CC") else b
    return v
v2, v3 = {}, {}
for ln in open(sys.argv[1]):
    c = ln.rstrip("\n").split("\t")
    if len(c) >= 3: v2[c[0]], v3[c[0]] = c[1], c[2]
reg, pierde_version, mejora, igual = [], [], [], 0
for ln in open(sys.argv[2]):
    c = ln.rstrip("\n").split("\t")
    slug, v4v = c[0], c[4]
    a, b = v2.get(slug, ""), v3.get(slug, "")
    if not resuelto(v4v):
        if resuelto(a) or resuelto(b): reg.append((slug, a, b, v4v, "NO-RESUELTO donde v2/v3 si"))
        continue
    if not resuelto(b) and not resuelto(a):
        mejora.append((slug, a, b, v4v)); continue
    if resuelto(b) and base(v4v) != base(b):
        reg.append((slug, a, b, v4v, "FAMILIA BASE distinta de v3")); continue
    if resuelto(b) and v4v != b:
        if base(v4v) == base(b) and len(v4v) < len(b):
            pierde_version.append((slug, a, b, v4v)); continue
        mejora.append((slug, a, b, v4v)); continue
    igual += 1
print("REGRESIONES (definicion sellada): %d" % len(reg))
for r in reg: print("  🔴 %s | v2=%s | v3=%s | v4=%s | %s" % r)
print("PIERDEN LA VERSION (celda a medias, 150-D4): %d" % len(pierde_version))
for r in pierde_version: print("  ⚠️  %s | v2=%s | v3=%s | v4=%s" % r)
print("MEJORAS (v4 resuelve donde v3 no, o afina): %d" % len(mejora))
for r in mejora: print("  ✅ %s | v2=%s | v3=%s | v4=%s" % r)
print("IDENTICAS: %d" % igual)
