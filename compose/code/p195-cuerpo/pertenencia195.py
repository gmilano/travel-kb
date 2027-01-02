#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`195-P3`: de las 35 filas NINGUNO de `194-P3`, cuantas NO PERTENECEN al corpus de concesiones.
La REGLA DE PERTENENCIA se sello en compose/predictions_pasada195.md ANTES de abrir un cuerpo.
CERO RED.  189-D1: control positivo Y negativo en la misma corrida.
"""
import os, re, subprocess, collections, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

rutas = {}
for l in open('compose/code/p195-cuerpo/poblacion195.tsv'):
    n, p, ruta = l.rstrip('\n').split('\t'); rutas[n] = ruta

filas = [l.rstrip('\n').split('\t') for l in open('compose/code/p194-cuerpo/clausula194.tsv')][1:]
ning  = [r for r in filas if r[2] == 'NINGUNO']

# ---- clasificador de PERTENENCIA (la regla sellada, una clase por rama) ----
# `195-D1`: el CONTROL POSITIVO cazo que la regla sellada ("otorga permisos a un tercero")
# deja FUERA la DEDICACION AL DOMINIO PUBLICO (Unlicense, CC0), que no concede un permiso:
# RENUNCIA al derecho.  Para un estudio el efecto es el mismo o mayor, asi que PERTENECE.
# 192-D1: el vocabulario se comprueba contra lo que el corpus ALMACENA, y este corpus
# almacena 3 Unlicense (desglose de `194-P3`).  El ensanche solo puede BAJAR el numero
# que `195-P3` puntua (control de MONOTONIA abajo, clausula `194-D4`).
DOMINIO = re.compile(r'released into the public domain|dedicate any and all copyright|'
                     r'public domain dedication|CC0 1\.0|no copyright|'
                     r'waive[sd]? all (of )?(his|her|their|its)? ?(rights|copyright)', re.I)
PERMISO = re.compile(r'permission is hereby granted|is hereby granted|hereby grants|'
                     r'you may (use|obtain|copy|redistribute)|licensee|grant(s|ed)? (you )?a|'
                     r'redistribution and use|permitted provided that|free of charge, to any person|'
                     r'this (program|library|software) is free software|se concede|otorga',
                     re.I)
# `195-D2`: la rama DOMINIO casaba la ODbL (25 kB de copyleft de BASE DE DATOS con share-alike)
# como "dominio publico" por el vocabulario de su PREAMBULO -- el error INVERSO de `89-D3` de
# `retail` (que llamo PROPIETARIA a la OpenLDAP por un "All rights reserved" de estilo BSD).
# Arreglo, el mismo que compro `89-D3`: resolver primero la FAMILIA NOMBRADA.
# Monotonia: ODbL y Elastic pasan de DEDICACION a CONCESION, las dos PERTENECEN ==> noP no cambia.
FAMILIA = [(re.compile(r'Open Database License|\bODbL\b', re.I),              'CONCESION_REAL_ODBL'),
           (re.compile(r'Elastic License 2\.0', re.I),                        'CONCESION_REAL_ELASTIC'),
           (re.compile(r'Sustainable Use License', re.I),                     'CONCESION_REAL_SUSTAINABLE'),
           (re.compile(r'Creative Commons Attribution|\bCC[- ]BY\b', re.I),    'CONCESION_REAL_CCBY')]

def clase(txt, nombre):
    t = txt.strip()
    if t == '': return 'VACIO'
    if re.fullmatch(r'404: Not Found\s*', t): return '404_ALMACENADO'
    if len(t) < 60 and re.search(r'not found|no such', t, re.I): return '404_ALMACENADO'
    if re.fullmatch(r'(?s)\s*(YEAR:.*|COPYRIGHT HOLDER:.*|\s*)+', t) and len(t) < 200:
        return 'PARAMETROS_PLANTILLA'
    low = nombre.lower()
    if low.endswith(('pyproject.toml', 'cargo.toml')): return 'MANIFIESTO'
    if 'readme' in low: return 'README'
    for rx, cl in FAMILIA:          # FAMILIA NOMBRADA primero (`195-D2`, leccion de `89-D3`)
        if rx.search(t): return cl
    if DOMINIO.search(t): return 'DEDICACION_DOMINIO_PUBLICO'
    if PERMISO.search(t): return 'CONCESION_REAL'
    if re.search(r'^\s*NOTICE', t) or low.endswith('notice'): return 'NOTICE'
    if re.search(r'copyright', t, re.I): return 'AVISO_COPYRIGHT'
    return 'SIN_CLAUSULA_DE_PERMISO'

PERTENECE = {'CONCESION_REAL', 'DEDICACION_DOMINIO_PUBLICO',
             'CONCESION_REAL_ODBL', 'CONCESION_REAL_ELASTIC',
             'CONCESION_REAL_SUSTAINABLE', 'CONCESION_REAL_CCBY'}

# ---- CONTROLES EN LA MISMA CORRIDA (189-D1), el positivo VERIFICADO antes (Patron 488) ----
pos = None
for r in filas:
    if r[2] == 'CLAUSULA' and r[0] in rutas:
        pos = r[0]; break
assert pos, "CONTROL ROTO: no hay cuerpo CLAUSULA con ruta"
tp = open(rutas[pos], encoding='utf-8', errors='replace').read()
cp = clase(tp, pos)
assert cp in PERTENECE, f"CONTROL POSITIVO ROTO: {pos} -> {cp}"
neg = 'tmp'
tn = open(rutas[neg], encoding='utf-8', errors='replace').read() if neg in rutas else ''
cn = clase(tn, neg)
assert cn not in PERTENECE, f"CONTROL NEGATIVO ROTO: {neg} -> {cn}"
print(f"CONTROLES (misma corrida): positivo {pos} -> {cp} ✅ | negativo {neg} -> {cn} ✅\n")

out, tally, falta = [], collections.Counter(), []
for r in ning:
    n = r[0]
    if n not in rutas: falta.append(n); continue
    txt = open(rutas[n], encoding='utf-8', errors='replace').read()
    c = clase(txt, n)
    tally[c] += 1
    out.append((n, c, len(txt.encode()), txt.strip().replace('\n', ' ')[:70]))

print(f"{'fichero':58s} {'clase':24s} {'bytes':>6s}  inicio")
for n, c, b, s in sorted(out, key=lambda x: (x[1], x[0])):
    print(f"{n:58s} {c:24s} {b:6d}  {s}")
print(f"\nsin ruta local: {len(falta)} {falta}")
estrecho = {'CONCESION_REAL'}  # la regla SELLADA, sin ensanchar
noP_estrecho = sum(v for k, v in tally.items() if k not in estrecho)
noP = sum(v for k, v in tally.items() if k not in PERTENECE)
assert noP <= noP_estrecho, (f"MONOTONIA ROTA (194-D4): ensanchar PERTENECE subio el recuento "
                             f"{noP_estrecho} -> {noP}; ensanchar solo puede bajarlo")
print(f"control de MONOTONIA (194-D4): regla ESTRECHA daria {noP_estrecho}, la ENSANCHADA da {noP} "
      f"-> baja en {noP_estrecho-noP}, direccion POSIBLE ✅\n")
print(f"\n--- desglose por clase (denominador {len(out)}) ---")
for k, v in tally.most_common(): print(f"  {k:24s} {v:3d}  ({100.0*v/len(out):.1f} %){'   <-- PERTENECE' if k in PERTENECE else ''}")
print(f"\n=== 195-P3: NO PERTENECEN = {noP} de {len(out)}  (cota [20,35]) -> "
      f"{'ACIERTO' if 20 <= noP <= 35 else 'REFUTADA'}")
json.dump({'no_pertenecen': noP, 'total': len(out), 'tally': dict(tally),
           'filas': out}, open('compose/code/p195-cuerpo/pertenencia195.json', 'w'), indent=1, ensure_ascii=False)
