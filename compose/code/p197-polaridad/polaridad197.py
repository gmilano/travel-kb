#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P2 (nominacion 2 de la 196): dar POLARIDAD al indice de entidades leyendo LA CELDA
DE VEREDICTO/CAUSA de la fila de tabla donde vive la cita -- NO por co-ocurrencia de linea,
que 196-D2 ya midio y REFUTO (precision 1 de 18).
Se corre sobre el indice RECONSTRUIDO de 197-P1 (dependencia declarada en el sobre).
Controles ESCRITOS A MANO (196-D1).  CERO RED."""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
SEP = re.compile(r'^\|[\s:|-]+\|\s*$')
# 197-D2: la v1 incluia `licencia|familia|concesion` en el vocabulario de POLARIDAD y el
# CONTROL POSITIVO ESCRITO A MANO la reventó antes de tocar un solo dato: sobre
# `| Repo | Licencia | Veredicto |` devolvia la columna 1 (Licencia) en vez de la 2.
# 🔑 Una celda de licencia dice «MIT»: eso es un VALOR, no una POLARIDAD (afirma/refuta).
# Incluirla habria inflado el numerador con celdas que no llevan polaridad ninguna.
# Arreglo: vocabulario restringido a veredicto de verdad, y si casan VARIAS columnas se
# toma la DERECHA (la columna de veredicto va por convencion al final de la fila).
VERED = re.compile(r'veredicto|causa|significa|qu[ée] (dice|es|tiene|significa)|resultado|estado', re.I)

def celdas(ln): return [c.strip() for c in ln.strip().strip('|').split('|')]

def tablas(f):
    """linea -> (cabecera, indice de la columna de veredicto) o None"""
    ls = open(f, encoding='utf-8', errors='replace').read().splitlines()
    out = {}; cab = None; col = None
    for i, ln in enumerate(ls, 1):
        if ln.startswith('|') and i < len(ls) and SEP.match(ls[i]):
            cab = celdas(ln)
            cand = [k for k,c in enumerate(cab) if VERED.search(c)]
            col = cand[-1] if cand else None          # la DERECHA (197-D2)
        elif not ln.startswith('|') and ln.strip() != '': cab = None; col = None
        out[i] = (cab, col)
    return ls, out

# ---- CONTROLES ESCRITOS A MANO, MISMA CORRIDA (189-D1, 196-D1) ----
print("== controles escritos a mano, misma corrida ==")
cab_ok = celdas("| Repo | Licencia | Veredicto |")
cand_ok = [k for k,c in enumerate(cab_ok) if VERED.search(c)]
icol = cand_ok[-1] if cand_ok else None
assert icol == 2, f"CTL+ ROTO: columna de veredicto detectada en {icol}, esperaba 2"
fila_ok = celdas("| `odoo/odoo` | LGPL-3.0 | 🔴 RESTRICTIVA |")
assert fila_ok[icol] == '🔴 RESTRICTIVA', "CTL+ ROTO: celda mal extraida"
print(f"  CTL+ cabecera con Veredicto -> columna {icol}, celda «{fila_ok[icol]}»  (debe no vacia)")
cab_no = celdas("| Repo | Estrellas | Fecha |")
assert not [k for k,c in enumerate(cab_no) if VERED.search(c)], "CTL- ROTO"
print("  CTL- cabecera SIN columna de veredicto -> sin polaridad  (correcto)")
print("  los dos controles PASAN\n")

filas = [l.split('\t') for l in open('compose/code/p197-ancla/entidades197.tsv',encoding='utf-8').read().splitlines()[1:]]
slugs = [f for f in filas if f[0] == 'SLUG']
print(f"denominador SLUG del indice reconstruido: {len(slugs)}")
L = {}; T = {}
for f in CONT: L[f], T[f] = tablas(f)
res = collections.Counter(); valores = collections.Counter(); sin = collections.Counter()
for clase, ent, ap, locus, ancla, ult in slugs:
    f, n = locus.rsplit(':',1); n = int(n)
    if f not in L: sin['fichero fuera de alcance'] += 1; continue
    ln = L[f][n-1] if 1 <= n <= len(L[f]) else ''
    if not ln.startswith('|'): res['SIN_POLARIDAD'] += 1; sin['la cita no esta en tabla'] += 1; continue
    cab, col = T[f][n]
    if cab is None: res['SIN_POLARIDAD'] += 1; sin['fila sin cabecera resoluble'] += 1; continue
    if col is None: res['SIN_POLARIDAD'] += 1; sin['tabla sin columna de veredicto'] += 1; continue
    cs = celdas(ln)
    if col >= len(cs) or not cs[col]: res['SIN_POLARIDAD'] += 1; sin['celda de veredicto VACIA'] += 1; continue
    res['CON_POLARIDAD'] += 1; valores[re.sub(r'[*`\[\]]','',cs[col])[:44]] += 1
tot = len(slugs)
print(f"\n  CON polaridad no vacia : {res['CON_POLARIDAD']:5d}  ({res['CON_POLARIDAD']/tot*100:.1f} %)")
print(f"  SIN polaridad          : {res['SIN_POLARIDAD']:5d}  ({res['SIN_POLARIDAD']/tot*100:.1f} %)")
print("\n  causas del SIN:")
for k,v in sin.most_common(): print(f"    {k:34s} {v}")
print(f"\n  valores de polaridad distintos: {len(valores)}   (193-D6: distribucion)")
for k,v in valores.most_common(12): print(f"    {v:5d}  «{k}»")
may = valores.most_common(1)
if may: print(f"\n  el valor mas frecuente aporta {may[0][1]/max(1,res['CON_POLARIDAD'])*100:.1f} % del numerador"
              f"  {'>50 % -- VA AL TITULAR' if may[0][1]/max(1,res['CON_POLARIDAD'])>0.5 else '(<50 %)'}")
print("\nFIN")
