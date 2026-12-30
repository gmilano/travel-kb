#!/usr/bin/env python3
"""138-P4 -- el barrido de alcance, UNA VEZ MAS Y BIEN (nominacion 4 de la 137).
Bar sellada: las CUATRO fixtures de articulado INTEGRO (MIT, Apache-2.0, LGPL-3.0, OSL-3.0)
dan 0 marcas, Y el recuento limpio se mantiene en 11 +- 2 => [9,13]. CERO RED: los cuatro
articulados integros SALEN DEL PROPIO CORPUS, no de la red.
"""
import collections, importlib.util, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
A2 = _carga("pasada137_alcance2.py", "A2")
M1 = _carga("pasada137_mencion.py", "M1")
marcas = A2.marcas
NO_CUENTA_SOLA = {"excluding"}

idx = M1.indice()
conocidos = M1.repos_con_rama(idx)

def leer(n):
    return open(idx[n], encoding="utf-8", errors="replace").read()

# --- las CUATRO fixtures NEGATIVAS: articulado INTEGRO, localizado EN EL CORPUS ---
def buscar_integro(firma, minimo):
    for n in sorted(idx):
        t = leer(n)
        if len(t) >= minimo and firma.lower() in t.lower():
            return n, t
    return None, None

FIRMAS = [
    ("MIT integra",      "permission is hereby granted, free of charge",      900),
    ("Apache-2.0 integra","apache license\n                           version 2.0", 9000),
    ("LGPL-3.0 integra", "gnu lesser general public license",                 6000),
    ("OSL-3.0 integra",  "open software license",                             4000),
]
fixtures = []
for etiqueta, firma, minimo in FIRMAS:
    n, t = buscar_integro(firma, minimo)
    if n is None:
        # segunda firma para Apache, cuyo encabezado lleva espaciado variable
        if etiqueta.startswith("Apache"):
            n, t = buscar_integro("licensed under the apache license, version 2.0", 9000)
    fixtures.append((etiqueta, n, t))

print("=== LAS CUATRO FIXTURES NEGATIVAS: ARTICULADO INTEGRO, SACADO DEL CORPUS ===")
fallo_fix = 0
for etiqueta, n, t in fixtures:
    if t is None:
        print("  🔴 %-22s NO LOCALIZADA EN EL CORPUS -- se declara, no se inventa" % etiqueta)
        fallo_fix += 1
        continue
    m = marcas(t)
    cuentan = set(m) - NO_CUENTA_SOLA
    ok = not cuentan
    if not ok: fallo_fix += 1
    print("  %-22s %-56s %6dB  marcas=%-22s cuentan=%-14s %s" % (
        etiqueta, n[:56], len(t), ",".join(sorted(m)) or "(ninguna)",
        ",".join(sorted(cuentan)) or "(ninguna)", "OK" if ok else "🔴 FALLA"))

# --- controles POSITIVOS, porque una negativa NO cuenta sola (89-D2 de retail) ---
print()
print("=== CONTROLES POSITIVOS (una negacion sola no es un control) ===")
POS = [("ruta real",  "All code in the clients/ folder is under Apache-2.0.", {"ruta"}),
       ("solo codigo","MIT License (code only)",                              {"solo_codigo"}),
       ("dual",       "This crate is dual-licensed under MIT or Apache-2.0.", {"dual"}),
       ("reserva",    "All rights reserved except as granted below.",         {"excepto"})]
fallo_pos = 0
for et, txt, esp in POS:
    got = set(marcas(txt)); ok = got == esp
    if not ok: fallo_pos += 1
    print("  %-14s %-24s %s" % (et, ",".join(sorted(got)) or "(ninguna)",
                                "OK" if ok else "🔴 FALLA esperaba %s" % esp))
if fallo_pos:
    sys.exit("🔴 CONTROLES POSITIVOS FALLIDOS: no se lee ningun veredicto")

# --- el recuento, sobre los 405 cuerpos ---
por_repo = collections.defaultdict(dict)
for nom in sorted(idx):
    txt = leer(nom)
    repo, fich = M1.clave_repo(nom, conocidos)
    for k, v in marcas(txt).items():
        por_repo[repo].setdefault(k, (fich, v))
partidos = {r: v for r, v in por_repo.items() if set(v) - NO_CUENTA_SOLA}
disp = collections.Counter(k for v in partidos.values() for k in v)

print()
print("=== RECUENTO LIMPIO: %d repositorios con alcance partido ===" % len(partidos))
for k in ("portions", "excluding", "excepto", "ruta", "solo_codigo", "dual"):
    print("  %-12s %3d" % (k, disp[k]))
print()
for r in sorted(partidos):
    for k, (f, v) in sorted(partidos[r].items()):
        print("  %-46s %-12s «%s»" % (r[:46], k, v.replace("\n", " ")[:44]))

n = len(partidos)
veredicto = "ACIERTO" if (fallo_fix == 0 and 9 <= n <= 13) else "REFUTADA"
json.dump({"bar": "4 fixtures integras 0 marcas Y recuento en [9,13]",
           "fixtures": [{"etiqueta": e, "cuerpo": c, "bytes": len(t) if t else 0,
                         "marcas": sorted(marcas(t)) if t else None,
                         "cuentan": sorted(set(marcas(t)) - NO_CUENTA_SOLA) if t else None}
                        for e, c, t in fixtures],
           "fixtures_fallidas": fallo_fix, "controles_positivos_fallidos": fallo_pos,
           "recuento": n, "disparos": dict(disp),
           "partidos": {r: {k: list(v) for k, v in d.items()} for r, d in partidos.items()},
           "veredicto": veredicto},
          open(os.path.join(AQUI, "pasada138_alcance.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print()
print("fixtures integras que fallan:", fallo_fix, "| recuento:", n, "| bar [9,13] =>", veredicto)
