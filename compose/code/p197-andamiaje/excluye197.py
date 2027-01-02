#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P3 (nominacion 3 de la 196): sacar el ANDAMIAJE DE INSTRUMENTO del corpus de cuerpos
por una REGLA DE PERTENENCIA EXPLICITA, y re-des-duplicar.
`repo()` es COPIA LITERAL de dedup651_195.py (192-D6, 193-D5): el des-duplicador NO cambia,
lo unico que cambia es QUIEN ENTRA.  Los ficheros NO se borran: el corpus es historico.
Controles ESCRITOS A MANO (196-D1).  CERO RED."""
import re, collections, os, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

def repo(n):                                     # <-- LITERAL de dedup651_195.py:12, sin tocar
    n = re.sub(r'__(main|master)__.*$', '', n)
    n = re.sub(r'__LICEN[CS]E.*$', '', n)
    n = re.sub(r'__COPYING.*$', '', n)
    n = re.sub(r'__(main|master)$', '', n)
    return n

# ---- REGLA DE PERTENENCIA, sellada en el sobre ----
# Un miembro es ANDAMIAJE si y solo si:
#  (a) su nombre lleva un prefijo de control de instrumento: CTRL_ o ARB_  (anclado a la IZQUIERDA)
#  (b) no contiene separador que produzca dos componentes no vacios  (t2, tmp)
PREFIJO = re.compile(r'^(CTRL|ARB)_')
def es_andamiaje(n):
    if PREFIJO.match(n): return 'prefijo de control'
    if '_' not in n.strip('_'): return 'sin separador'
    return None

nombres = [l.split('\t')[0] for l in open('compose/code/p196-procedencia/poblacion196.tsv')]
assert len(nombres) == 651, f"DENOMINADOR ROTO: {len(nombres)} != 651"

# ---- CONTROLES ESCRITOS A MANO, EN LA MISMA CORRIDA (189-D1, 196-D1) ----
# El par que distingue "excluir andamiaje" de "excluir odoo": el MISMO repo con y sin prefijo.
print("== controles escritos a mano, misma corrida ==")
ctl = [("odoo_odoo__20.0__LICENSE",       None,                 "debe SOBREVIVIR"),
       ("CTRL_odoo_odoo__20.0__LICENSE",  'prefijo de control', "debe ser EXCLUIDO"),
       ("ARB_nvaccess_nvda__master__readme.md", 'prefijo de control', "debe ser EXCLUIDO"),
       ("t2",                             'sin separador',      "debe ser EXCLUIDO"),
       ("0chu0_Triply-travel-planner__master__pyproject.toml", None, "debe SOBREVIVIR")]
for n, esp, nota in ctl:
    got = es_andamiaje(n)
    assert got == esp, f"CONTROL ROTO: {n} -> {got!r}, esperaba {esp!r}"
    print(f"  {'EXCLUIDO ' if got else 'SOBREVIVE'} {n:46s} {nota}")
# Patron 488: los positivos se VERIFICAN en la poblacion antes de usarse
for n, _, _ in ctl:
    assert n in nombres, f"CONTROL NO VERIFICADO: {n} no esta en poblacion196.tsv"
print("  los 5 controles PASAN y los 5 estan verificados en la poblacion\n")

causa = collections.Counter(); fuera = []
dentro = []
for n in nombres:
    c = es_andamiaje(n)
    if c: causa[c] += 1; fuera.append((n, c))
    else: dentro.append(n)
print(f"miembros del corpus            : {len(nombres)}")
print(f"excluidos por la regla         : {len(fuera)}")
for k, v in causa.most_common(): print(f"    {k:22s} {v}")
for n, c in fuera: print(f"      - {n}   [{c}]")
print(f"miembros que entran            : {len(dentro)}")

base  = len({repo(n) for n in nombres})
nuevo = len({repo(n) for n in dentro})
print(f"\nrepositorios des-duplicados ANTES (linea base 195) : {base}")
print(f"repositorios des-duplicados DESPUES de excluir     : {nuevo}")
print(f"caida                                             : {base - nuevo}")
# monotonia: excluir miembros no puede SUBIR el recuento
assert nuevo <= base, "MONOTONIA ROTA: excluir miembros ha SUBIDO el recuento"
print(f"control de monotonia: {nuevo} <= {base} OK")
with open('compose/code/p197-andamiaje/dedup197.tsv','w',encoding='utf-8') as o:
    o.write("repositorio\tficheros\n")
    g = collections.defaultdict(list)
    for n in dentro: g[repo(n)].append(n)
    for r, ns in sorted(g.items()): o.write(f"{r}\t{len(ns)}\n")
print("\nFIN")
