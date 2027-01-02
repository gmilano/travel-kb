#!/usr/bin/env python3
# pasada 196 -- integridad del INDICE DE ENTIDADES de la 195.
# Pregunta: el primer_locus de cada entidad, CONTIENE esa entidad?
# 186-D3: todo instrumento que cita fichero:linea se re-corre.  CERO RED.
import subprocess, os, re, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
filas = [l.split('\t') for l in open('compose/code/p195-indice/entidades195.tsv',encoding='utf-8').read().splitlines()[1:]]
cache = {}
def L(f):
    if f not in cache: cache[f] = open(f,encoding='utf-8').read().splitlines()
    return cache[f]
def norm(s):
    s = re.sub(r'[*`_~\[\]]','',s)
    return re.sub(r'\s+',' ',s).lower()
tally = collections.Counter(); malos = collections.defaultdict(list)
for clase, ent, ap, primero, ultimo in filas:
    f, n = primero.rsplit(':',1); n = int(n); ls = L(f)
    if not (1 <= n <= len(ls)):
        tally[(clase,'LOCUS_FUERA_DE_RANGO')] += 1; malos[clase].append((primero,ent,'fuera de rango')); continue
    if norm(ent) in norm(ls[n-1]): tally[(clase,'OK')] += 1
    else:
        tally[(clase,'NO_CONTIENE')] += 1; malos[clase].append((primero,ent,ls[n-1][:70]))
print("clase x veredicto del primer_locus:")
for k,v in sorted(tally.items()): print(f"  {k[0]:6s} {k[1]:22s} {v}")
tot_malos = sum(v for k,v in tally.items() if k[1]!='OK')
print(f"\nTOTAL entidades: {len(filas)}   loci que NO contienen su entidad: {tot_malos}  ({tot_malos/len(filas)*100:.1f} %)")
for clase in malos:
    print(f"\n--- {clase}: {len(malos[clase])} malos, primeros 6 ---")
    for locus,ent,ln in malos[clase][:6]: print(f"  {locus} ent=«{ent[:38]}»  linea=«{ln}»")
print("\nFIN")
