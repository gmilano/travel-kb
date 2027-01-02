#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Des-duplicacion por REPOSITORIO de la salida de `194-P3`. CERO RED.
`194-D1`: el primer des-duplicador aplicaba las sustituciones en el ORDEN EQUIVOCADO y devolvia
39 de 39 repositorios distintos, es decir, "no hay duplicados" -- cuando la lista impresa contenia
pares a simple vista. Cazado MIRANDO EL DATO, no por un control. Familia de `89-D4`/`89-D7`.
"""
import re, collections, os, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

def repo(n):
    n = re.sub(r'__(main|master)__.*$', '', n)   # 1. rama + fichero
    n = re.sub(r'__LICEN[CS]E.*$', '', n)        # 2. fichero sin rama
    n = re.sub(r'__COPYING.*$', '', n)
    n = re.sub(r'__(main|master)$', '', n)       # 3. rama colgando
    return n

# CONTROL del propio des-duplicador (189-D1), con POSITIVO y NEGATIVO en la misma corrida
casos = [("BernardLeclerc_ARINC-424__master__LICENSE", "BernardLeclerc_ARINC-424"),
         ("sfomuseum_go-bcbp__LICENSE",                "sfomuseum_go-bcbp"),
         ("joeyates_metar-parser__main__COPYING",      "joeyates_metar-parser"),
         ("api-platform_schema-generator",             "api-platform_schema-generator")]  # negativo: no cambia
for entrada, esperado in casos:
    got = repo(entrada)
    assert got == esperado, f"CONTROL ROTO: {entrada} -> {got}, esperaba {esperado}"
print("control del des-duplicador OK (3 positivos + 1 negativo, misma corrida)\n")

rows = [l.rstrip('\n').split('\t') for l in open('compose/code/p194-cuerpo/clausula194.tsv')][1:]
cl   = [r for r in rows if r[2] == 'CLAUSULA']
g = collections.defaultdict(list)
for r in cl: g[repo(r[0])].append(r)

print(f"filas CLAUSULA                 : {len(cl)}")
print(f"REPOSITORIOS distintos         : {len(g)}   <=== numero honesto")
dups = {k: v for k, v in g.items() if len(v) > 1}
print(f"repos con >1 fila              : {len(dups)} (= {sum(len(v) for v in dups.values())} filas)")
for k, v in sorted(dups.items()):
    fams = sorted(set(x[1] for x in v))
    print(f"  {k:44s} {len(v)} filas {fams}{'  <-- FAMILIAS DISTINTAS' if len(fams)>1 else ''}")

fam = collections.Counter(v[0][1] for v in g.values())
print("\npor familia, POR REPOSITORIO:")
for k, c in fam.most_common(): print(f"  {k:14s} {c:3d}  ({100.0*c/len(g):.1f} %)")

den = set(repo(r[0]) for r in rows)
print(f"\ndenominador: 86 filas -> {len(den)} repositorios distintos")
print(f"tasa por repositorio: {len(g)}/{len(den)} = {100.0*len(g)/len(den):.1f} %")
with open('compose/code/p194-cuerpo/resueltos194.tsv','w') as out:
    out.write("repositorio\tfamilia\tcanal\n")
    for k, v in sorted(g.items()): out.write(f"{k}\t{v[0][1]}\tCLAUSULA\n")
