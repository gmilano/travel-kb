#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`195-P5` (nominacion 5 de la 194): des-duplicar los 651 cuerpos por REPOSITORIO.
`repo()` es COPIA LITERAL de compose/code/p194-cuerpo/dedup194.py:16 (`192-D6`, `193-D5`).
`194-D1`: control positivo Y negativo en la misma corrida, casos a mano.
`194-D4`: control de MONOTONIA -- ensanchar el normalizador solo puede BAJAR el numero.
`Patron 509`: los cuatro ejes contra la linea base, declarados en el sobre.  CERO RED.
"""
import re, collections, os, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

def repo(n):                                     # <-- LITERAL de dedup194.py:16, sin tocar
    n = re.sub(r'__(main|master)__.*$', '', n)
    n = re.sub(r'__LICEN[CS]E.*$', '', n)
    n = re.sub(r'__COPYING.*$', '', n)
    n = re.sub(r'__(main|master)$', '', n)
    return n

def repo_ancho(n):                               # ensanchado, SOLO para el control de monotonia
    n = repo(n)
    n = re.sub(r'__[A-Za-z0-9._-]+$', '', n)     # cualquier __FICHERO colgando
    return n

nombres = [l.split('\t')[0] for l in open('compose/code/p195-cuerpo/poblacion195.tsv')]
assert len(nombres) == 651, f"DENOMINADOR ROTO: {len(nombres)} != 651"

# ---- CONTROLES EN LA MISMA CORRIDA (189-D1 / 194-D1), casos a mano ----
# los 4 de dedup194.py se conservan SIN TOCAR + 2 positivos nuevos del corpus real
casos = [("BernardLeclerc_ARINC-424__master__LICENSE",            "BernardLeclerc_ARINC-424"),
         ("sfomuseum_go-bcbp__LICENSE",                           "sfomuseum_go-bcbp"),
         ("joeyates_metar-parser__main__COPYING",                 "joeyates_metar-parser"),
         ("api-platform_schema-generator",                        "api-platform_schema-generator"),  # negativo
         ("oracle__hospitality-api-docs__main__LICENSE.txt",      "oracle__hospitality-api-docs"),
         ("visa_trusted-agent-protocol__main__LICENSE.md",        "visa_trusted-agent-protocol")]
for e, esp in casos:
    g = repo(e); assert g == esp, f"CONTROL ROTO: {e} -> {g}, esperaba {esp}"
# Patron 488: el positivo se VERIFICA antes de usarse -- los 2 nuevos estan en la poblacion
for e, _ in casos[4:]:
    assert e in nombres, f"CONTROL NO VERIFICADO: {e} no esta en poblacion195.tsv"
print(f"controles OK ({len(casos)-1} positivos + 1 negativo, misma corrida; "
      f"los 2 nuevos verificados contra la poblacion)\n")

g = collections.defaultdict(list)
for n in nombres: g[repo(n)].append(n)
distintos = len(g)

# ---- CONTROL DE MONOTONIA (194-D4) ----
ancho = len({repo_ancho(n) for n in nombres})
assert ancho <= distintos, (f"MONOTONIA ROTA: el normalizador ENSANCHADO da {ancho} > {distintos}; "
                            f"ensanchar solo puede bajar el recuento")
print(f"control de MONOTONIA (194-D4): sellado={distintos}, ensanchado={ancho} "
      f"-> baja en {distintos-ancho}, direccion POSIBLE ✅\n")

dups = {k: v for k, v in g.items() if len(v) > 1}
nfilas_dup = sum(len(v) for v in dups.values())
print(f"slugs de entrada (denominador)   : {len(nombres)}")
print(f"REPOSITORIOS distintos           : {distintos}   <=== numero que puntua")
print(f"repositorios con >1 fichero      : {len(dups)}  ({nfilas_dup} ficheros)")
print(f"ficheros sobrantes por duplicado : {nfilas_dup - len(dups)}\n")
top = sorted(dups.items(), key=lambda kv: -len(kv[1]))
print("los 12 repositorios con mas ficheros:")
for k, v in top[:12]: print(f"  {len(v):3d}  {k}")
mx = len(top[0][1]) - 1 if top else 0
print(f"\nmiembro dominante del lado DUPLICADO: {top[0][0]} con {len(top[0][1])} ficheros "
      f"= {100.0*mx/(nfilas_dup-len(dups)):.1f} % de los {nfilas_dup-len(dups)} sobrantes"
      if top else "")
print(f"\n=== 195-P5: repositorios distintos = {distintos}  (cota [560,640]) -> "
      f"{'ACIERTO' if 560 <= distintos <= 640 else 'REFUTADA'}")
with open('compose/code/p195-cuerpo/dedup651_195.tsv','w') as o:
    o.write("repositorio\tficheros\tnombres\n")
    for k, v in sorted(g.items()): o.write(f"{k}\t{len(v)}\t{','.join(sorted(v))}\n")
