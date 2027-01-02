#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 196 -- 196-P2 (nominacion 2). CERO RED.
Por cada fila CIFRA de entidades195.tsv va a su primer_locus y extrae el SUJETO:
  - si la linea empieza por '|'  -> la PRIMERA CELDA de la fila
  - si no                        -> las 8 PALABRAS anteriores a la cifra en esa linea
184-D1: toda ruta se comprueba; aborta si un locus no existe.
Patron 517: el filtro de 'vacio' se ancla por los DOS lados (^...$) y lleva control de monotonia.
Patron 516: se auditan los dos extremos (vacios Y mas largos) antes de leer el veredicto.
"""
import subprocess, os, re, collections, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

TSV = 'compose/code/p195-indice/entidades195.tsv'
filas = [l.split('\t') for l in open(TSV,encoding='utf-8').read().splitlines()[1:]]
cifras = [f for f in filas if f[0] == 'CIFRA']
print(f"denominador (filas CIFRA)      : {len(cifras)}")

cache = {}
def lineas(f):
    if f not in cache: cache[f] = open(f,encoding='utf-8').read().splitlines()
    return cache[f]

VACIO = re.compile(r'^\s*$')                      # Patron 517: anclado por los dos lados
def limpia(s):
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)      # enlaces -> texto
    s = re.sub(r'[*`_~#]', '', s)
    return s.strip()

def norm(s):  # para comparar sujeto con la propia cifra
    return re.sub(r'\s+','',limpia(s)).lower()

res = []
for clase, ent, ap, primero, ultimo in cifras:
    f, n = primero.rsplit(':',1); n = int(n)
    L = lineas(f)
    assert 1 <= n <= len(L), f"184-D1: {primero} NO EXISTE"      # aborta
    ln = L[n-1]
    if ln.lstrip().startswith('|'):
        canal = 'TABLA'
        celdas = [c for c in ln.strip().strip('|').split('|')]
        sujeto = limpia(celdas[0]) if celdas else ''
    else:
        canal = 'PROSA'
        pos = ln.lower().find(ent.lower())
        antes = ln[:pos] if pos > 0 else ''
        sujeto = ' '.join(limpia(antes).split()[-8:])
    degenerado = bool(sujeto) and norm(sujeto) == norm(ent)
    res.append(dict(entidad=ent, locus=primero, canal=canal, sujeto=sujeto,
                    vacio=bool(VACIO.match(sujeto)), degenerado=degenerado))

estricto = sum(1 for r in res if not r['vacio'] and not r['degenerado'])
laxo     = sum(1 for r in res if not r['vacio'])
print(f"canal TABLA / PROSA            : {sum(1 for r in res if r['canal']=='TABLA')} / {sum(1 for r in res if r['canal']=='PROSA')}")
print(f"sujeto vacio (anclado ^\\s*$)   : {sum(1 for r in res if r['vacio'])}")
print(f"sujeto == la propia cifra      : {sum(1 for r in res if r['degenerado'])}")
print(f"NUMERADOR ESTRICTO (no vacio y no degenerado): {estricto}")
print(f"numerador LAXO     (solo no vacio)           : {laxo}")

# --- CONTROL DE MONOTONIA (Patron 517): ensanchar solo puede SUBIR
assert laxo >= estricto, f"MONOTONIA ROTA: laxo {laxo} < estricto {estricto}"
print(f"monotonia: laxo {laxo} >= estricto {estricto}  OK")

# --- CONTROLES en la misma corrida (189-D1), el positivo verificado (Patron 488)
pos = next((r for r in res if r['canal']=='TABLA' and not r['vacio'] and not r['degenerado']), None)
neg = next((r for r in res if r['canal']=='PROSA' and r['vacio']), None)
print(f"\nCTL+ (tabla, celda util) : {pos['locus'] if pos else 'NO HALLADO'} -> «{pos['sujeto'][:60] if pos else ''}»")
print(f"CTL- (prosa, linea que EMPIEZA por la cifra) : {neg['locus'] if neg else 'NO HALLADO'} -> vacio={neg['vacio'] if neg else '-'}")
assert pos is not None, "CTL+ FALLA"
assert neg is not None, "CTL- FALLA: ninguna linea de prosa empieza por su cifra"

# --- Patron 516: los DOS extremos
print("\n--- 5 VACIOS (extremo bajo) ---")
for r in [r for r in res if r['vacio']][:5]: print(f"  {r['locus']} [{r['canal']}] cifra=«{r['entidad'][:40]}»")
print("--- 5 DEGENERADOS (el sujeto ES la cifra) ---")
for r in [r for r in res if r['degenerado']][:5]: print(f"  {r['locus']} [{r['canal']}] cifra=«{r['entidad'][:40]}» sujeto=«{r['sujeto'][:40]}»")
print("--- 5 SUJETOS MAS LARGOS (extremo alto) ---")
for r in sorted(res, key=lambda r: -len(r['sujeto']))[:5]: print(f"  {r['locus']} [{r['canal']}] len={len(r['sujeto'])} «{r['sujeto'][:70]}»")

# --- dominancia por valor (193-D6)
c = collections.Counter(r['entidad'] for r in res if not r['vacio'] and not r['degenerado'])
top = c.most_common(3)
print(f"\ndominancia (193-D6): cifra mas frecuente del numerador = {top}")
print(f"  aporta {top[0][1]/estricto*100:.1f} % del numerador" if estricto else "")

json.dump(res, open('compose/code/p196-sujeto/sujeto196.json','w'), ensure_ascii=False, indent=1)
print("\nFIN n=%d" % len(res))
