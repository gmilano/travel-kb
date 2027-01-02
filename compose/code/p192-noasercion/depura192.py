#!/usr/bin/env python3
# pasada 192 -- 192-P1: sacar NOASSERTION del vocabulario y re-cosechar cambian191.tsv.
# 191-P1 / nominacion 1: un no-dato NO entra en un vocabulario de valores.
# CERO RED. Lee solo el TSV de la 191.
import subprocess, sys, os

root = subprocess.run(["git","rev-parse","--show-toplevel"],
                      capture_output=True, text=True).stdout.strip()
os.chdir(root)                                   # 191-D5: toda instrumento arranca aqui
SRC = "compose/code/p191-vocabulario/cambian191.tsv"
assert os.path.exists(SRC), f"ruta declarada no existe: {SRC}"   # 184-D1

NO_DATO = {"NOASSERTION", "UNKNOWN", "N/A", "NONE", ""}
PERMISIVAS = {"MIT","Apache-2.0","BSD-2-Clause","BSD-3-Clause","BSD","ISC","Zlib",
              "Unlicense","CC0","CC0-1.0","UPL-1.0","MPL-2.0-permisiva","0BSD","Apache"}
RECIPROCAS = {"GPL","GPL-2.0","GPL-3.0","AGPL","AGPL-3.0","LGPL","LGPL-2.1","LGPL-3.0",
              "MPL-2.0","OSL-3.0","EUPL-1.2","CC-BY-SA","SSPL"}

def fam(celda):
    return [x.strip() for x in celda.split(",") if x.strip() and x.strip().upper() not in NO_DATO]

filas = [l.rstrip("\n").split("\t") for l in open(SRC, encoding="utf-8")][1:]
print(f"poblacion: {len(filas)} filas de datos")

conservan, pierden = [], []
for slug, base, ext in filas:
    b, e = fam(base), fam(ext)
    # cambio REAL = el conjunto depurado difiere del base depurado
    if set(e) != set(b) and e:
        conservan.append((slug, base, ext, b, e))
    else:
        pierden.append((slug, base, ext, b, e))

print(f"CONSERVAN cambio real: {len(conservan)}")
print(f"PIERDEN el cambio (era NOASSERTION): {len(pierden)}")

perm_a_recip = []
for slug, base, ext, b, e in conservan:
    if (not b or any(x in PERMISIVAS for x in b)) and any(x in RECIPROCAS for x in e):
        perm_a_recip.append((slug, base, ext))

print(f"permisiva->reciproca entre las que conservan: {len(perm_a_recip)}")
for s, ba, ex in perm_a_recip:
    print(f"   PERM->RECIP  {s}\t{ba}\t->\t{ex}")

# 189-D1: control positivo y negativo EN LA MISMA CORRIDA
pos = [r for r in conservan if r[0] == "ClickHouse/adsb.exposed"]
neg = [r for r in pierden   if r[0] == "Abrechen2/TravStats"]
print(f"\nCONTROL POSITIVO ClickHouse/adsb.exposed conserva: {'SI -- OK' if pos else 'NO -- INSTRUMENTO ROTO'}")
print(f"CONTROL NEGATIVO Abrechen2/TravStats pierde:     {'SI -- OK' if neg else 'NO -- INSTRUMENTO ROTO'}")

with open("compose/code/p192-noasercion/conservan192.tsv","w",encoding="utf-8") as fh:
    fh.write("slug\tbase\text\tbase_depurada\text_depurada\n")
    for s,ba,ex,b,e in conservan:
        fh.write(f"{s}\t{ba}\t{ex}\t{'|'.join(b) or '-'}\t{'|'.join(e) or '-'}\n")
with open("compose/code/p192-noasercion/pierden192.tsv","w",encoding="utf-8") as fh:
    fh.write("slug\tbase\text\n")
    for s,ba,ex,b,e in pierden:
        fh.write(f"{s}\t{ba}\t{ex}\n")
print("\nFIN")
