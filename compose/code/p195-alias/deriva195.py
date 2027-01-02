#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Primera consulta util del INDICE, el mismo dia que se construye: para cada uno de los 22
pares VERIFICADOS HOY por HEAD (`195-P4`), cuantas veces se cita el nombre RETIRADO frente al
VIVO en los 8 ficheros de contenido.  Lee entidades195.tsv, no el texto.  CERO RED.
NO es una cota: se declara como medida derivada, no sellada.
"""
import os, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
ap, loc = {}, {}
for l in open('compose/code/p195-indice/entidades195.tsv'):
    c, e, n, p, u = l.rstrip('\n').split('\t')
    if c == 'SLUG': ap[e] = int(n); loc[e] = p
pares = [l.rstrip('\n').split('\t') for l in open('compose/code/p195-alias/verifica22_195.tsv')]
pares = [p for p in pares if p[0] == 'RENOMBRADO']
assert len(pares) == 22, f"ENTRADA ROTA: {len(pares)} pares RENOMBRADO, esperaba 22"

filas = []
for _, v, n, *_ in pares:
    av, an = ap.get(v.lower(), 0), ap.get(n.lower(), 0)
    filas.append((av, an, v, n, loc.get(v.lower(), '-')))
filas.sort(reverse=True)
print(f"{'retirado':44s} {'ret':>5s} {'vivo':>5s}  {'nuevo':44s}")
for av, an, v, n, lv in filas: print(f"{v:44s} {av:5d} {an:5d}  {n:44s}")
peor  = [f for f in filas if f[0] > f[1]]
igual = [f for f in filas if f[0] == f[1]]
print(f"\npares donde el RETIRADO se cita MAS que el vivo : {len(peor)} de 22")
print(f"pares empatados                                 : {len(igual)} de 22")
print(f"citas totales al nombre RETIRADO                : {sum(f[0] for f in filas)}")
print(f"citas totales al nombre VIVO                    : {sum(f[1] for f in filas)}")
dom = max(filas, key=lambda f: f[0])
print(f"miembro dominante del lado RETIRADO             : {dom[2]} con {dom[0]} "
      f"({100.0*dom[0]/sum(f[0] for f in filas):.1f} % del total retirado)")
sin = sum(1 for f in filas if f[1] == 0)
print(f"pares cuyo nombre VIVO no aparece NI UNA VEZ     : {sin} de 22")
