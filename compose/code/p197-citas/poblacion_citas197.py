#!/usr/bin/env python3
# pasada 197 -- PRE-SELLO. Poblacion de las citas `fichero:linea` ESCRITAS A MANO
# en los 8 ficheros de contenido. Patron 518 se midio sobre el INDICE (maquina);
# esto es otra poblacion: la PROSA PUBLICADA.  CERO RED.
import subprocess, os, re, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
# una cita es <ruta md>:<numero>
pat = re.compile(r'((?:agents|repos|verticals|intel|compose)/[A-Za-z0-9_./-]+\.md):(\d+)')
por_destino = collections.Counter(); por_origen = collections.Counter(); total = 0
for f in CONT:
    for i, ln in enumerate(open(f, encoding='utf-8').read().splitlines(), 1):
        for dest, n in pat.findall(ln):
            total += 1; por_destino[dest] += 1; por_origen[f] += 1
print(f"TOTAL citas fichero:linea escritas en prosa = {total}\n")
print("por FICHERO CITADO (destino):")
PREP = {'agents/trending.md','repos/trending.md'}
prep_tot = 0
for d, c in sorted(por_destino.items(), key=lambda x: -x[1]):
    marca = '  <-- PREPENDE' if d in PREP else ''
    if d in PREP: prep_tot += c
    print(f"  {d:28s} {c:5d}{marca}")
print(f"\ncitas que apuntan a un fichero que PREPENDE = {prep_tot}")
print("\npor fichero que CITA (origen):")
for o, c in sorted(por_origen.items(), key=lambda x: -x[1]): print(f"  {o:28s} {c:5d}")
print("\nFIN")
