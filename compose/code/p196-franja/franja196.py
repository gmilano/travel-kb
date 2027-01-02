#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 196 -- 196-P5 (nominacion 5). La franja FUENTE-DISPONIBLE. CERO RED.
195-D4 evitado por diseno: NO se usa `grep --include` detras de directorios. Se itera sobre
las rutas que poblacion196.tsv ya resolvio, una por linea, y el recuento de ficheros LEIDOS
se imprime y se compara antes de leer el veredicto (Patron 516).
`repo()` LITERAL de dedup651_195.py:12 (192-D6).
"""
import re, os, subprocess, collections, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

def repo(n):                                     # <-- LITERAL, sin tocar
    n = re.sub(r'__(main|master)__.*$', '', n)
    n = re.sub(r'__LICEN[CS]E.*$', '', n)
    n = re.sub(r'__COPYING.*$', '', n)
    n = re.sub(r'__(main|master)$', '', n)
    return n

MARCAS = [('Elastic License',  r'Elastic\s+License'),
          ('Sustainable Use',  r'Sustainable\s+Use'),
          ('Business Source',  r'Business\s+Source'),
          ('Commons Clause',   r'Commons\s+Clause'),
          ('PolyForm',         r'PolyForm')]

filas = [l.rstrip('\n').split('\t') for l in open('compose/code/p196-procedencia/poblacion196.tsv')]
assert len(filas) == 651, f"DENOMINADOR ROTO: {len(filas)}"
repos_totales = len({repo(f[0]) for f in filas})
print(f"cuerpos a leer: {len(filas)}   repositorios tras repo(): {repos_totales}")

leidos = 0
porrepo = collections.defaultdict(set)
pormarca = collections.Counter()
detalle = {}
for nombre, pasada, ruta in filas:
    if not os.path.isfile(ruta):
        raise SystemExit(f"184-D1: {ruta} NO EXISTE")
    txt = open(ruta, 'rb').read().decode('utf-8', 'replace')
    leidos += 1
    for etiqueta, pat in MARCAS:
        if re.search(pat, txt, re.I):
            porrepo[repo(nombre)].add(etiqueta)
            pormarca[etiqueta] += 1
            detalle.setdefault(repo(nombre), []).append((etiqueta, nombre))

# Patron 516: el recuento de ficheros leidos se comprueba ANTES de leer el veredicto
assert leidos == 651, f"195-D4: leidos {leidos} != 651"
print(f"ficheros LEIDOS: {leidos}  == 651  OK (195-D4 evitado: sin grep --include)")

# CONTROLES en la misma corrida (189-D1), positivos verificados (Patron 488)
POS = {'SauloCruz_TipPool__LICENSE': 'Elastic License',
       'cotletdev_omio-api-mcp-server': 'Elastic License',
       'n8n-io_n8n__LICENSE.md': 'Sustainable Use'}
nombres = {f[0] for f in filas}
for k in POS: assert k in nombres, f"CONTROL NO VERIFICADO (Patron 488): {k}"
for k, esp in POS.items():
    got = porrepo.get(repo(k), set())
    assert esp in got, f"CTL+ ROTO: {k} -> {got}, esperaba {esp}"
print(f"CTL+ OK: los 3 positivos casan su marca ({', '.join(POS)})")

neg = next(f[0] for f in filas if repo(f[0]) not in porrepo)
print(f"CTL- : «{neg}» no casa ninguna marca -> {repo(neg) not in porrepo}")

n = len(porrepo)
print(f"\n=== 196-P5 ===")
print(f"REPOSITORIOS EN LA FRANJA: {n}   <-- NUMERADOR QUE PUNTUA  (denominador {repos_totales})")
print("\nreparto por marca (193-D6):")
for etiqueta, _ in MARCAS:
    nr = sum(1 for r, ms in porrepo.items() if etiqueta in ms)
    print(f"   {etiqueta:18s} {nr:3d} repositorios  ({nr/n*100:5.1f} % de la franja)   [{pormarca[etiqueta]} cuerpos]")
print("\n--- la franja, uno a uno ---")
for r in sorted(porrepo): print(f"   {r[:56]:56s} {','.join(sorted(porrepo[r]))}")
json.dump({k: sorted(v) for k, v in porrepo.items()}, open('compose/code/p196-franja/franja196.json','w'), ensure_ascii=False, indent=1)
print(f"\nFIN n={leidos}")
