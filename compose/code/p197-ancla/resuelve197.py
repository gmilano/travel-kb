#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P1, segunda mitad: comprobar el indice NUEVO (con ancla) de dos maneras.
  (A) TAL CUAL  -> cuantos loci no contienen su entidad.  Es la cifra que SELLE el sobre.
  (B) TRAS UN PREPEND SIMULADO de K lineas en los dos ficheros que PREPENDEN -> cuantos
      se pueden RE-ENCONTRAR por el ancla.  Es lo que la cota quiere saber de verdad,
      porque (A) es cierta por construccion.
Controles ESCRITOS A MANO (196-D1: jamas tomados del dato).  CERO RED."""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
PREP = {'agents/trending.md','repos/trending.md'}
K = 80   # lineas que esta pasada prependera, con margen

def norm(s):
    s = re.sub(r'[*`_~\[\]]','',s); return re.sub(r'\s+',' ',s).lower()
def anc(ln):
    return re.sub(r'\s+',' ',ln.strip())[:90]

filas = [l.split('\t') for l in open('compose/code/p197-ancla/entidades197.tsv',encoding='utf-8').read().splitlines()[1:]]
base = {f: open(f,encoding='utf-8',errors='replace').read().splitlines() for f in
        {x[3].rsplit(':',1)[0] for x in filas}}

# ---------- CONTROLES ESCRITOS A MANO (196-D1) ----------
print("== controles escritos a mano, en la MISMA corrida (189-D1) ==")
ctl_pos_ent, ctl_pos_linea = 'odoo/odoo', 'la plataforma `odoo/odoo` es un ERP permisivo'
ctl_neg_ent, ctl_neg_linea = 'odoo/odoo', 'esta linea no nombra ningun repositorio en absoluto'
ok_pos = norm(ctl_pos_ent) in norm(ctl_pos_linea)
ok_neg = norm(ctl_neg_ent) not in norm(ctl_neg_linea)
print(f"  CTL+ entidad={ctl_pos_ent!r} en linea escrita a mano -> {'OK' if ok_pos else 'FALLA'}  (debe OK)")
print(f"  CTL- entidad={ctl_neg_ent!r} en linea escrita a mano -> {'NO_CONTIENE' if ok_neg else 'FALLA'}  (debe NO_CONTIENE)")
assert ok_pos and ok_neg, "CONTROL REVENTADO: el comparador no distingue contiene/no contiene"
# control positivo del RESOLVEDOR por ancla, tambien escrito a mano
fake = ['relleno']*K + ['la plataforma `odoo/odoo` es un ERP permisivo']
hit = [i for i,l in enumerate(fake,1) if anc(l)==anc(ctl_pos_linea)]
print(f"  CTL+ resolvedor: ancla re-encontrada en linea {hit}  (debe ser [{K+1}])")
assert hit == [K+1], "CONTROL REVENTADO: el resolvedor por ancla no re-encuentra"
print("  los tres controles escritos a mano PASAN\n")

# ---------- (A) el indice nuevo, TAL CUAL ----------
tally = collections.Counter(); malos = []
for clase, entidad, ap, locus, ancla_tx, ult in filas:
    f, n = locus.rsplit(':',1); n = int(n); ls = base[f]
    if not (1 <= n <= len(ls)) or norm(entidad) not in norm(ls[n-1]):
        tally[(clase,'NO_CONTIENE')] += 1; malos.append((locus,entidad,ls[n-1][:60] if 1<=n<=len(ls) else 'FUERA'))
    else: tally[(clase,'OK')] += 1
A = sum(v for k,v in tally.items() if k[1]!='OK')
print(f"(A) indice NUEVO tal cual: {len(filas)} entidades, loci que NO contienen su entidad = {A}")
for k,v in sorted(tally.items()): print(f"     {k[0]:6s} {k[1]:12s} {v}")

# ---------- (B) tras un PREPEND simulado ----------
sim = {f: (['<<linea prependida>>']*K + ls if f in PREP else ls) for f,ls in base.items()}
# Patron 509 / rendimiento: indexar ancla -> lineas UNA vez por fichero.  La v1 escaneaba
# el fichero entero por entidad (5.094 x 161.246) y hubo que pararla; su log quedo SIN `FIN`
# y por eso NO se consumio (193-D8).  El resultado que produce es el MISMO.
IDX = {}
for f, ls in sim.items():
    d = {}
    for i, l in enumerate(ls, 1): d.setdefault(anc(l), []).append(i)
    IDX[f] = d
por_num = collections.Counter(); por_ancla = collections.Counter(); irrecuperables = []
for clase, entidad, ap, locus, ancla_tx, ult in filas:
    f, n = locus.rsplit(':',1); n = int(n); ls = sim[f]
    # canal 1: el NUMERO (lo que hace el indice de la 195)
    if 1 <= n <= len(ls) and norm(entidad) in norm(ls[n-1]): por_num[f in PREP] += 1
    # canal 2: el ANCLA (lo que anade esta pasada)
    cand = IDX[f].get(ancla_tx, [])
    if cand and norm(entidad) in norm(ls[cand[0]-1]): por_ancla[f in PREP] += 1
    elif f in PREP: irrecuperables.append((locus, entidad, ancla_tx[:50]))
np, na = por_num[True], por_ancla[True]
tp = sum(1 for x in filas if x[3].rsplit(':',1)[0] in PREP)
ta = len(filas) - tp
print(f"\n(B) tras PREPEND simulado de K={K} lineas en los dos ficheros que PREPENDEN:")
print(f"     entidades cuyo primer_locus cae en un fichero que PREPENDE : {tp}")
print(f"       resueltas por NUMERO de linea (canal de la 195) : {np:5d}  ({np/tp*100:.1f} %)")
print(f"       resueltas por ANCLA DE TEXTO  (canal de la 197) : {na:5d}  ({na/tp*100:.1f} %)")
print(f"     entidades en los seis que APENDAN : {ta}")
print(f"       por NUMERO {por_num[False]}   por ANCLA {por_ancla[False]}")
print(f"\n     irrecuperables por ancla en los que prependen: {len(irrecuperables)}")
for l,e,a in irrecuperables[:5]: print(f"       {l} ent=«{e[:30]}» ancla=«{a}»")
print("\nFIN")
