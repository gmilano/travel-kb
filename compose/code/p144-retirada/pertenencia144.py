#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P1` -- nominacion 1 de la 144 (`143-D8`): RE-ENUMERAR la poblacion de ausencia
con una REGLA DE PERTENENCIA EXPLICITA. CERO RED.

Tres condiciones, escritas enteras en el sobre `3e7023a` antes de correr:
 (a) la linea empieza por `|`                                   -> ya en el censo de la 142
 (b) el slug es el SUJETO de la linea                           -> `143-D6`
 (c) el texto afirma ausencia CON FRONTERA POR LA DERECHA       -> `143-D5`
"""
import re, sys, json, collections

FICHEROS = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]

# --- (c) vocabulario de la 142, CON frontera por la derecha (`143-D5`) ------------
# Lo que NO afirma ausencia aunque lo parezca: «sin licencia comercial» (restriccion),
# «sin licencia de uso», «sin licencia previa» -> son PROHIBICIONES, respuesta contraria.
NO_AUSENCIA = r"(?!\s*(comercial|de\s+uso|previa|expresa|escrita|del\s+titular))"
AUSENCIA_ESTRICTA = re.compile(
    r"(sin\s+(archivo\s+de\s+)?licencia\b" + NO_AUSENCIA +
    r"|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)\b"
    r"|sin\s+concesi[oó]n\b"
    r"|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)\b"
    r"|no\s+(tiene|hay)\s+licencia\b" + NO_AUSENCIA +
    r"|SIN\s+ARCHIVO\s+DE\s+LICENCIA\b)",
    re.IGNORECASE)

# --- el vocabulario de la 142 TAL CUAL, para el control de reproduccion -----------
AUSENCIA_142 = re.compile(
    r"(sin\s+(archivo\s+de\s+)?licencia"
    r"|sin\s+fichero\s+de\s+(licencia|concesi[oó]n)"
    r"|sin\s+concesi[oó]n"
    r"|no\s+(tiene|hay)\s+(archivo|fichero)\s+de\s+(licencia|concesi[oó]n)"
    r"|no\s+(tiene|hay)\s+licencia"
    r"|SIN\s+ARCHIVO\s+DE\s+LICENCIA)",
    re.IGNORECASE)

SLUG = re.compile(r"github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9._-]+)")
NO_REPO = {"orgs", "topics", "search", "features", "apps", "settings", "about",
           "pricing", "collections", "sponsors", "login", "marketplace"}

def limpia(r): return r[:-4] if r.endswith(".git") else r

def slugs_de(texto):
    out = []
    for o, r in SLUG.findall(texto):
        if o.lower() in NO_REPO:
            continue
        s = f"{o}/{limpia(r)}"
        if s not in out:
            out.append(s)
    return out

def campos(linea):
    """Campos de una fila markdown: se quitan el primer y el ultimo pipe."""
    p = linea.rstrip("\n").split("|")
    if p and p[0].strip() == "": p = p[1:]
    if p and p[-1].strip() == "": p = p[:-1]
    return p

def sujeto(linea):
    """(b) Sujeto := primer slug de la PRIMERA celda que traiga slug, empezando por la 1."""
    for c in campos(linea):
        s = slugs_de(c)
        if s:
            return s[0]
    return None

# ---------------------------------------------------------------- recoleccion ----
filas = []   # (fichero, nlinea, linea, campos_n)
mal_formadas = []
cab = {}
for f in FICHEROS:
    for n, linea in enumerate(open(f, encoding="utf-8"), 1):
        if not linea.startswith("|"):
            continue
        nf = len(campos(linea))
        # guarda de forma (`Patron 304`): cabecera del bloque = fila cuya siguiente es |---
        filas.append((f, n, linea, nf))

# celdas del censo 142 (poblacion sellada) -----------------------------------------
celdas_142 = []
for f, n, linea, nf in filas:
    if not AUSENCIA_142.search(linea):
        continue
    ss = slugs_de(linea)
    if not ss:
        continue
    for s in ss:
        celdas_142.append({"fichero": f, "linea": n, "slug": s, "texto": linea, "campos": nf})

filas_142 = len({(c["fichero"], c["linea"]) for c in celdas_142})
slugs_142 = len({c["slug"] for c in celdas_142})

print("=== CONTROL DE REPRODUCCION: ¿sale el censo de la 142 con su propio vocabulario? ===")
print(f"   celdas           esperado 300   medido {len(celdas_142)}   "
      f"{'OK' if len(celdas_142)==300 else 'DISCREPA'}")
print(f"   filas            esperado 292   medido {filas_142}   "
      f"{'OK' if filas_142==292 else 'DISCREPA'}")
print(f"   slugs distintos  esperado 238   medido {slugs_142}   "
      f"{'OK' if slugs_142==238 else 'DISCREPA'}")
print()

# ------------------------------------------------- controles de la regla NUEVA ----
print("=== CONTROLES DE LA REGLA DE PERTENENCIA, ANTES DEL VEREDICTO (misma funcion) ===")
SINTETICA = "| x | github.com/gmilano/no-existe-144 | No sin licencia comercial |\n"
casos = [
    ("POS", "maicen/bim-guard", "agents/top.md", 2907, "debe PASAR"),
    ("POS", "Badfishdivers/dchq-core", "verticals/solutions.md", 2610, "debe PASAR"),
    ("NEG", "alibaba-flyai/flyai-skill", "agents/top.md", 8090, "debe CAER por (b)"),
]
def pasa(linea, slug):
    if not linea.startswith("|"):            return False, "(a)"
    if sujeto(linea) != slug:                return False, "(b)"
    if not AUSENCIA_ESTRICTA.search(linea):  return False, "(c)"
    return True, "-"

for tipo, slug, fich, ln, esperado in casos:
    linea = open(fich, encoding="utf-8").read().split("\n")[ln-1] + "\n"
    ok, causa = pasa(linea, slug)
    print(f"   {tipo}  {slug:42s} {fich}:{ln}  -> pasa={ok} causa={causa}   ({esperado})")
ok, causa = pasa(SINTETICA, "gmilano/no-existe-144")
print(f"   NEG  {'(fila sintetica)':42s} -                      -> pasa={ok} causa={causa}   (debe CAER por (c))")
print()

# --------------------------------------------------------------- el veredicto ----
pasan, caen_b, caen_c = [], [], []
for c in celdas_142:
    if sujeto(c["texto"]) != c["slug"]:
        caen_b.append(c); continue
    if not AUSENCIA_ESTRICTA.search(c["texto"]):
        caen_c.append(c); continue
    pasan.append(c)

print("=== `144-P1` -- VEREDICTO. Cota sellada: 255. ACIERTO [245,275] ===")
print(f"   poblacion sellada (censo 142)                 {len(celdas_142)}")
print(f"   CAEN por (b) el slug no es el sujeto          {len(caen_b)}")
print(f"   CAEN por (c) afirma RESTRICCION, no ausencia  {len(caen_c)}")
print(f"   >>> PASAN LA REGLA DE PERTENENCIA             {len(pasan)}")
print(f"   slugs distintos que sobreviven                {len({c['slug'] for c in pasan})}")
print()
print("=== DESGLOSE NOMINAL (obligacion sellada: sin esto la cota NO se puntua) ===")
print(f"-- las {len(caen_b)} que caen por (b): el veredicto es de OTRO slug de la misma linea --")
for c in caen_b:
    print(f"   {c['fichero']}:{c['linea']:<6} {c['slug']:45s} sujeto real = {sujeto(c['texto'])}")
print()
print(f"-- las {len(caen_c)} que caen por (c): RESTRICCION leida como ausencia --")
for c in caen_c:
    frag = re.sub(r"\s+", " ", c["texto"])[:150]
    print(f"   {c['fichero']}:{c['linea']:<6} {c['slug']:45s}")
    print(f"        {frag}")

json.dump({"poblacion": len(celdas_142), "pasan": len(pasan),
           "caen_b": [{k: v for k, v in c.items() if k != 'texto'} for c in caen_b],
           "caen_c": [{k: v for k, v in c.items() if k != 'texto'} for c in caen_c],
           "slugs_pasan": sorted({c["slug"] for c in pasan})},
          open("compose/code/p144-retirada/pertenencia144.json", "w"), indent=1, ensure_ascii=False)
