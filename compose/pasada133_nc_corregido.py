#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 133 — `133-D2` CORREGIDO. El marcador NO COMERCIAL de mi primera version
disparaba sobre el UNLICENSE, que es una dedicacion al DOMINIO PUBLICO.

Causa: el Unlicense enumera «for any purpose, commercial or non-commercial» como
propositos PERMITIDOS. Mi regex leyo la PALABRA sin mirar el VERBO -- exactamente
`Patrón 243`, el defecto que esta KB lleva ocho pasadas registrando, cometido por mi
en el fichero donde media el de otros (igual que `132-D4`).

Arreglo: una licencia es NO COMERCIAL si el termino aparece RESTRINGIENDO, no
enumerado junto a «commercial» como alternativa permitida.
"""
import json, os, re, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("L", os.path.join(AQUI, "lector_concesion_v5.py"))
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

# Positivo: el termino RESTRINGE
RESTRINGE = re.compile(r'NonCommercial|Noncommercial|non-commercial purposes only|'
                       r'PolyForm Noncommercial|Sustainable Use License', re.I)
# Negativo: el termino aparece ENUMERADO como proposito permitido => NO restringe
ENUMERA = re.compile(r'commercial\s+or\s+non-?commercial|'
                     r'non-?commercial\s+or\s+commercial', re.I)

def es_no_comercial(txt):
    if ENUMERA.search(txt) and not re.search(r'NonCommercial', txt):
        return False, "enumerado como proposito PERMITIDO (no restringe)"
    if RESTRINGE.search(txt):
        return True, RESTRINGE.search(txt).group(0)
    return False, ""

vistos = {}
for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
    for p in sorted(glob.glob(os.path.join(d, "*"))):
        if os.path.isfile(p):
            vistos[os.path.basename(p)] = p

# CONTROL POSITIVO y NEGATIVO obligatorios, impresos SIEMPRE (`89-D2` de retail:
# una asercion negativa sola no es un control).
print("=== CONTROLES ===")
ctrl = [("CC BY-NC-SA 4.0 (debe ser NO COMERCIAL)",
         "Attribution-NonCommercial-ShareAlike 4.0 International", True),
        ("Unlicense (debe ser COMERCIAL-OK)",
         "for any purpose, commercial or non-commercial, and by any means", False)]
for nombre, muestra, esperado in ctrl:
    got, _ = es_no_comercial(muestra)
    print(f"  {nombre:46s} -> {got}  {'OK' if got == esperado else 'FALLA'}")

sin_nombre, nc = [], []
for nom, ruta in sorted(vistos.items()):
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    fam, _ = L.familia(txt)
    ok, v, q, g = L.concede(txt)
    if ok and fam is None:
        flag, por = es_no_comercial(txt)
        sin_nombre.append(nom)
        if flag:
            nc.append({"cuerpo": nom, "por": por,
                       "primera_linea": next((l.strip() for l in txt.splitlines() if l.strip()), "")})
print(f"\nCONCEDE con familia NO NOMBRADA: {len(sin_nombre)} de {len(vistos)} cuerpos")
print(f"de ellos NO COMERCIALES (corregido): {len(nc)}\n")
for f in nc:
    print(f"  🔴 {f['cuerpo'][:56]:56s} «{f['primera_linea'][:48]}»  [{f['por']}]")
json.dump({"n_cuerpos": len(vistos), "n_sin_nombre": len(sin_nombre),
           "n_no_comercial_corregido": len(nc), "no_comerciales": nc},
          open(os.path.join(AQUI, "pasada133_nc_corregido.json"), "w",
               encoding="utf-8"), indent=1, ensure_ascii=False)
