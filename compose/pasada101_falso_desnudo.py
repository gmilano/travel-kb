#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🥇🥇🥇 `101-M5`: LA FAMILIA DESNUDA ERA UN ARTEFACTO DEL LECTOR -- pasada 101.

MECANISMO SOSPECHADO (y probado abajo con fixturas): `valor_declarado()` de la 99
borra la metrica de bytes con

    RE_METRICA = r'[,;]?\s*\b[0-9][0-9.,\xa0 ]*\s*B\b.*$'

y la clase `[0-9.,\xa0 ]*` **admite digitos, puntos, comas Y ESPACIOS**. En una celda
como `**Apache-2.0**, 11.357 B \`c71d239...\`` el `[0-9]` inicial engancha el **`2`
de la VERSION**, la clase se come `.0, 11.357 `, y `B` cierra. Resultado:

    "Apache-2.0, 11.357 B c71d239df917"  ->  "Apache-"  -> strip -> "Apache"

🔑 **Una celda que YA TRAE SU VERSION se le presenta al clasificador como DESNUDA.**

CONSECUENCIA, Y ES LA RAZON DE SER DE ESTE FICHERO: `100-M3 = 95` y `101-M3 = 95`
**no miden 95 celdas sin version. Miden 95 celdas que el lector no sabe leer.**
🔴 **Las dos pasadas coincidieron EXACTO porque reprodujeron el mismo defecto, y la
reproduccion exacta se leyo como confirmacion.** Obligacion 116 pide re-derivar una
cifra heredada de los BYTES: se re-derivo con el MISMO instrumento, y eso no es
re-derivar, es repetir.
"""
import re, json, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
FAM = carga("compose/pasada99_familias_publicadas.py", "famF")
DES = carga("compose/pasada100_desnudas.py", "desF")

print("="*78)
print("  FIXTURAS: controles POSITIVOS y NEGATIVOS antes de tocar el corpus")
print("  (`89-D2` de retail: un control negativo solo es control si algo POSITIVO")
print("   pasa a su lado)")
print("="*78)
FIX = [
 # (celda cruda, que deberia dar, clase)
 ("**Apache-2.0**, 11.357 B `c71d239df917`", "Apache-2.0", "POSITIVO: version + metrica"),
 ("**Apache-2.0**",                          "Apache-2.0", "POSITIVO: version sin metrica"),
 ("**Apache**, 11.357 B `c71d239df917`",     "Apache",     "NEGATIVO: desnuda de verdad + metrica"),
 ("**Apache**",                              "Apache",     "NEGATIVO: desnuda de verdad"),
 ("**EUPL-1.2**, 13.818 B / `15ccc20698d9`", "EUPL-1.2",   "POSITIVO: la que SI se escribio"),
 ("**GPL-3.0**, 35.149 B",                   "GPL-3.0",    "POSITIVO: GPL con metrica"),
 ("**MIT**, 1.074 B `18590907f84a`",         "MIT",        "NEGATIVO: MIT no tiene version"),
]
fallos = 0
for celda, esperado, clase in FIX:
    obt = FAM.valor_declarado(celda)
    ok = (obt == esperado)
    fallos += (not ok)
    print(f"  {'✅' if ok else '🔴'} [{clase}]")
    print(f"      celda    {celda!r}")
    print(f"      esperado {esperado!r}   obtenido {obt!r}")
print(f"\n  fixturas que FALLAN con el lector heredado: {fallos} de {len(FIX)}")

# --- censo real sobre el corpus -----------------------------------------
print("\n" + "="*78)
print("  `101-M5`: DE LAS 95 'DESNUDAS', CUANTAS TRAEN YA SU VERSION EN EL CRUDO")
print("="*78)
VERSIONADAS = {"Apache","GPL","AGPL","LGPL","EUPL","MPL","BSD","CC BY"}
# version presente en el CRUDO = la familia seguida de un numero de version
RE_VER = lambda fam: re.compile(
    rf'(?<![\w-]){re.escape(fam)}[\s-]*v?\d+(?:\.\d+)?', re.I)

celdas, _ = FAM.celdas_de_columna_licencia()
clas = collections.Counter(); ejemplos = collections.defaultdict(list)
for cel, f, i in celdas:
    v = FAM.valor_declarado(cel)
    if not v or len(v) > 60: continue
    fam, _r = DES.desnuda(v)
    if not fam or fam not in VERSIONADAS: continue
    crudo = cel.replace("**","").replace("`","")
    if RE_VER(fam).search(crudo):
        clas["FALSO DESNUDO (ya trae version)"] += 1
        ejemplos["falso"].append((f, i, fam, crudo.strip()[:90]))
    else:
        clas["DESNUDA DE VERDAD"] += 1
        ejemplos["real"].append((f, i, fam, crudo.strip()[:90]))
tot = sum(clas.values())
for k, n in clas.most_common():
    print(f"    {k:<34} {n:>3}  ({100*n/tot:.1f} %)")
print(f"    {'SUMA':<34} {tot:>3}   (obligacion 118)")

print("\n  🔴 muestra de FALSOS DESNUDOS (la celda YA dice su version):")
for f, i, fam, c in ejemplos["falso"][:8]:
    print(f"     {f}:{i} [{fam}] {c}")
print("\n  ✅ muestra de DESNUDAS DE VERDAD:")
for f, i, fam, c in ejemplos["real"][:8]:
    print(f"     {f}:{i} [{fam}] {c}")

json.dump({"fixturas_fallidas": fallos, "clasificacion": dict(clas),
           "falsos": ejemplos["falso"], "reales": ejemplos["real"]},
          open("compose/pasada101_falso_desnudo.json","w"), indent=1, ensure_ascii=False)
print("\n  escrito compose/pasada101_falso_desnudo.json")
