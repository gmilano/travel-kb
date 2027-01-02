#!/usr/bin/env python3
# pasada 196 -- 196-D?: auditoria del CTL+ de 196-P2 (Patron 516).
# Cuantos sujetos del numerador salen de una fila de CABECERA (la linea siguiente es un separador)
# o de una fila SEPARADORA.  Una cabecera NO es un sujeto: es el nombre de la columna.
import subprocess, os, re, json, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
res = json.load(open('compose/code/p196-sujeto/sujeto196.json'))
cache = {}
def L(f):
    if f not in cache: cache[f] = open(f,encoding='utf-8').read().splitlines()
    return cache[f]
SEP = re.compile(r'^\s*\|[\s:|-]+\|\s*$')
cab = []; sep = []
for r in res:
    if r['canal'] != 'TABLA' or r['vacio'] or r['degenerado']: continue
    f, n = r['locus'].rsplit(':',1); n = int(n); ls = L(f)
    if SEP.match(ls[n-1]): sep.append(r); continue
    if n < len(ls) and SEP.match(ls[n]): cab.append(r)
num = sum(1 for r in res if not r['vacio'] and not r['degenerado'])
print(f"numerador estricto de 196-P2            : {num}")
print(f"  de ellos, sujeto de una fila CABECERA : {len(cab)}")
print(f"  de ellos, el locus ES un SEPARADOR    : {len(sep)}")
print(f"  numerador con cabeceras descontadas   : {num - len(cab) - len(sep)}")
print(f"\ncabeceras distintas usadas como sujeto: {collections.Counter(r['sujeto'] for r in cab).most_common(12)}")
print("\n--- ejemplos ---")
for r in (cab+sep)[:8]: print(f"  {r['locus']} cifra=«{r['entidad'][:34]}» sujeto=«{r['sujeto'][:34]}»")
print("FIN")
