#!/usr/bin/env python3
# 197-P3, auditoria del extremo (Patron 516): 564 cae en el BORDE ALTO del intervalo.
# Antes de leer el veredicto como limpio: queda inflado el recuento por OTRA causa?
# `repo()` solo recorta __main__/__master__. Un cuerpo guardado bajo OTRA rama (p.ej. 20.0)
# se queda como clave propia. CERO RED.
import re, collections, os, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
def repo(n):
    n = re.sub(r'__(main|master)__.*$', '', n); n = re.sub(r'__LICEN[CS]E.*$', '', n)
    n = re.sub(r'__COPYING.*$', '', n);         n = re.sub(r'__(main|master)$', '', n)
    return n
nombres = [l.split('\t')[0] for l in open('compose/code/p196-procedencia/poblacion196.tsv')]
dentro = [n for n in nombres if not re.match(r'^(CTRL|ARB)_', n) and '_' in n.strip('_')]
claves = sorted({repo(n) for n in dentro})
# una clave con un sufijo __<algo> que NO es main/master = rama no-default sin colapsar
sospech = [k for k in claves if re.search(r'__[A-Za-z0-9._-]+$', k)]
print(f"claves tras excluir andamiaje: {len(claves)}")
print(f"claves con sufijo __<rama-no-default> sin colapsar: {len(sospech)}")
for k in sospech: print(f"    {k}")
# cuantas de esas tienen ADEMAS una clave hermana sin el sufijo => MISMO repositorio, 2 claves
hermanas = [(k, re.sub(r'__[A-Za-z0-9._-]+$','',k)) for k in sospech]
dobles = [(k,h) for k,h in hermanas if h in set(claves) and h != k]
print(f"\nde esas, las que TIENEN hermana sin sufijo (= el mismo repo contado DOS veces): {len(dobles)}")
for k,h in dobles: print(f"    {k}  ==  {h}")
print(f"\nvalor defendible tras colapsar esas {len(dobles)}: {len(claves)-len(dobles)}")
print("FIN")
