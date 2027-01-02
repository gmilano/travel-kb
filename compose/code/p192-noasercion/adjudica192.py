#!/usr/bin/env python3
# pasada 192 -- 192-D1: el vocabulario de depura192.py estaba clavado en SPDX CON VERSION
# (OSL-3.0, UPL-1.0) mientras el corpus almacena la FAMILIA DESNUDA (OSL, UPL, EPL).
# Esto NO re-puntua la cota: 190-P1 manda puntuar a MANO. Se publica como evidencia del defecto.
import subprocess, os
root = subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip()
os.chdir(root)
SRC="compose/code/p192-noasercion/conservan192.tsv"
assert os.path.exists(SRC)

# vocabulario por FAMILIA DESNUDA, normalizando la version fuera
PERM = {"MIT","APACHE","BSD","ISC","ZLIB","UNLICENSE","CC0","UPL","0BSD","WTFPL","X11"}
RECIP= {"GPL","AGPL","LGPL","MPL","OSL","EUPL","EPL","CC-BY-SA","SSPL","CDDL"}
NOLIB= {"CC-BY-NC","BSL","ELASTIC","POLYFORM","SSPL"}   # no-libre / fuente-disponible

def base_fam(x):
    x=x.strip().upper()
    for sep in ("-1.1","-1.2","-2.0","-3.0","-2.1","-1.0"):
        if x.endswith(sep): x=x[:-len(sep)]
    return x

def klass(fams):
    out=set()
    for f in fams:
        b=base_fam(f)
        if b in PERM: out.add("PERM")
        elif b in RECIP: out.add("RECIP")
        elif b in NOLIB: out.add("NOLIBRE")
        else: out.add(f"DESCONOCIDA:{b}")
    return out

filas=[l.rstrip("\n").split("\t") for l in open(SRC,encoding="utf-8")][1:]
print(f"{'slug':<44}{'base':<18}{'ext':<18} veredicto")
perm2recip=[]; gana_perm=[]; desconocidas=set()
for slug,_,_,bd,ed in filas:
    b=[x for x in bd.split("|") if x and x!="-"]
    e=[x for x in ed.split("|") if x and x!="-"]
    kb,ke=klass(b),klass(e)
    desconocidas|={x.split(":")[1] for x in kb|ke if x.startswith("DESCONOCIDA")}
    v=[]
    if ("PERM" in kb or not b) and "RECIP" in ke and "RECIP" not in kb:
        v.append("PERM->RECIP"); perm2recip.append(slug)
    if not b and "PERM" in ke:
        v.append("GANA-PERMISIVA"); gana_perm.append(slug)
    if set(e) < set(b):
        v.append("ENCOGE(ext subconjunto de base)")
    print(f"{slug:<44}{'|'.join(b) or '-':<18}{'|'.join(e) or '-':<18} {', '.join(v) or '-'}")

print(f"\nPERM->RECIP genuinas: {len(perm2recip)} -> {perm2recip}")
print(f"GANAN PERMISIVA desde sin-familia: {len(gana_perm)} -> {gana_perm}")
print(f"familias que el vocabulario NO conoce: {sorted(desconocidas) or 'ninguna'}")
print("FIN")
