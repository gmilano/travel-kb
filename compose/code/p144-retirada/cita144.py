#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-D1` / `Patron 307` -- la condicion (d) que el sobre `3e7023a` NO sello.

Una KB append-only que se AUDITA A SI MISMA escribe filas que CITAN una celda de
ausencia. Para cualquier regex de ausencia, la cita es indistinguible de la afirmacion.
Senal que las separa: la cita trae la REFERENCIA `fichero.md:NNN` en la propia fila.
CERO RED.
"""
import re, json, collections, sys
sys.path.insert(0, "compose/code/p144-retirada")
import importlib.util
spec = importlib.util.spec_from_file_location("p", "compose/code/p144-retirada/pertenencia144.py")

FICHEROS = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
AUS = re.compile(r"(sin\s+(archivo\s+de\s+)?licencia|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
                 r"|sin\s+concesi[oó]n|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
                 r"|no\s+(tiene|hay)\s+licencia|SIN\s+ARCHIVO\s+DE\s+LICENCIA)", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs","topics","search","features","apps","settings","about","pricing",
           "collections","sponsors","login","marketplace"}
# (d) la fila CITA una celda de esta KB: `fichero.md:NNN`
CITA = re.compile(r"\b(agents|repos|verticals|intel|compose)/[a-z_]+\.md:\d+")

def slugs_de(t):
    out=[]
    for o,r in SLUG.findall(t):
        if o.lower() in NO_REPO: continue
        r = r[:-4] if r.endswith(".git") else r
        s=f"{o}/{r}"
        if s not in out: out.append(s)
    return out

print("=== CONTROLES DE LA CONDICION (d), ANTES DEL VEREDICTO (misma regex CITA) ===")
ctl = [("POS", "| x | `agents/top.md:6488` **SIN CONCESIÓN** | github.com/a/b |", "debe ser CITA"),
       ("POS", "| y | `repos/foundations.md:9467` **SIN CONCESIÓN** | github.com/c/d |", "debe ser CITA"),
       ("NEG", "| z | github.com/e/f | 🔴 **SIN LICENCIA** · no hay fichero | 0 |", "NO debe ser cita"),
       ("NEG", "| w | github.com/g/h | sin concesión, 404 en 15 grafías | 2026-02-04 |", "NO debe ser cita")]
for t, linea, esp in ctl:
    print(f"   {t}  cita={bool(CITA.search(linea))!s:5s}  ({esp})")
print()

filas = []
for f in FICHEROS:
    for n, ln in enumerate(open(f, encoding="utf-8"), 1):
        if not ln.startswith("|") or not AUS.search(ln):
            continue
        ss = slugs_de(ln)
        if not ss: continue
        for s in ss:
            filas.append({"fichero": f, "linea": n, "slug": s,
                          "cita": bool(CITA.search(ln)), "texto": ln})

citas   = [c for c in filas if c["cita"]]
afirmas = [c for c in filas if not c["cita"]]
print("=== `144-D1` -- CUANTO DE LA POBLACION DE AUSENCIA ES UNA CITA DE SI MISMA ===")
print(f"   celdas que casan el vocabulario de ausencia (poblacion de hoy)  {len(filas)}")
print(f"   de ellas, CITAN una celda de esta KB (`fichero.md:NNN`)         {len(citas)}")
print(f"   de ellas, AFIRMAN ausencia de su propio sujeto                  {len(afirmas)}")
print(f"   slugs distintos tras quitar las citas                           {len({c['slug'] for c in afirmas})}  (eran 238)")
print()
por_f = collections.Counter(c["fichero"] for c in citas)
print("   citas por fichero:", dict(por_f))
print()
print("=== LAS CITAS, NOMINALES (las 7 de la 143 + la historia previa) ===")
for c in citas:
    print(f"   {c['fichero']}:{c['linea']:<6} {c['slug']:46s} -> cita {CITA.search(c['texto']).group(0)}")
json.dump({"poblacion_hoy": len(filas), "citas": len(citas), "afirman": len(afirmas),
           "slugs_afirman": sorted({c["slug"] for c in afirmas}),
           "lista_citas": [{k:v for k,v in c.items() if k!="texto"} for c in citas]},
          open("compose/code/p144-retirada/cita144.json","w"), indent=1, ensure_ascii=False)
