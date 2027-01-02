#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P6: de las citas `fichero:linea` ESCRITAS A MANO en la prosa publicada, cuantas
apuntan a una linea que ya NO soporta lo que la cita afirma.
Comparativa DENTRO de la misma corrida: los 2 ficheros que PREPENDEN vs los 6 que APENDAN.
Controles ESCRITOS A MANO (196-D1).  Control de monotonia (Patron 517).  CERO RED."""
import os, re, subprocess, collections
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
CONT = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
PREP = {'agents/trending.md','repos/trending.md'}
cita  = re.compile(r'((?:agents|repos|verticals|intel|compose)/[A-Za-z0-9_./-]+\.md):(\d+)')
tok_bt = re.compile(r'`([^`]{3,60})`')
tok_gu = re.compile(r'\u00ab([^\u00bb]{3,80})\u00bb')
def norm(s):
    s = re.sub(r'[*`_~\[\]\u00ab\u00bb]','',s); return re.sub(r'\s+',' ',s).lower()
def tokens(ln, ancho=False):
    out = []
    bruto = tok_bt.findall(ln) + tok_gu.findall(ln)
    if ancho:  # version ENSANCHADA para el control de monotonia (Patron 517)
        bruto += re.findall(r'\*\*([^*]{3,60})\*\*', ln)
    for t in bruto:
        t = t.strip()
        if cita.search(t): continue
        if re.fullmatch(r'\d{2,3}-[PDGFR]\d+', t): continue
        if re.fullmatch(r'Patr\u00f3n \d+|Receta [\w-]+', t): continue
        if len(t) >= 3: out.append(t)
    return out

# ---------- CONTROLES ESCRITOS A MANO (196-D1: jamas tomados del dato) ----------
print("== controles escritos a mano, en la MISMA corrida (189-D1) ==")
pos_citante = "como dice `odoo/odoo` en agents/top.md:1"
pos_citada  = "| [odoo/odoo](https://github.com/odoo/odoo) | LGPL-3.0 |"
neg_citante = "como dice `qloapps/qloapps` en agents/top.md:1"
neg_citada  = "esta linea no nombra ese repositorio en absoluto"
p_ok = any(norm(t) in norm(pos_citada) for t in tokens(pos_citante))
n_ok = not any(norm(t) in norm(neg_citada) for t in tokens(neg_citante))
print(f"  CTL+ (token SI esta en la linea citada) -> {'SOPORTADA' if p_ok else 'FALLA'}   (debe SOPORTADA)")
print(f"  CTL- (token NO esta en la linea citada) -> {'NO_SOPORTADA' if n_ok else 'FALLA'} (debe NO_SOPORTADA)")
assert p_ok and n_ok, "CONTROL REVENTADO"
print("  los dos controles escritos a mano PASAN\n")

lineas = {f: open(f,encoding='utf-8',errors='replace').read().splitlines() for f in CONT}
def medir(ancho, soloev=False):
    res = collections.Counter(); detalle = []
    for o in CONT:
        for i, ln in enumerate(lineas[o], 1):
            for dest, n in cita.findall(ln):
                if dest not in CONT: continue
                g = 'PREPENDE' if dest in PREP else 'APENDA'
                if soloev and not tokens(ln, False):
                    res[(g,'NO_EVALUABLE')] += 1; continue   # denominador FIJO al estrecho
                tk = tokens(ln, ancho)
                if not tk: res[(g,'NO_EVALUABLE')] += 1; continue
                nn = int(n); ls = lineas[dest]
                if not (1 <= nn <= len(ls)):
                    res[(g,'NO_SOPORTADA')] += 1; detalle.append((g,o,i,dest,nn,'FUERA DE RANGO',tk[:2])); continue
                diana = norm(ls[nn-1])
                if any(norm(t) in diana for t in tk): res[(g,'SOPORTADA')] += 1
                else:
                    res[(g,'NO_SOPORTADA')] += 1; detalle.append((g,o,i,dest,nn,ls[nn-1][:55],tk[:2]))
    return res, detalle
# 197-D1: la v1 comparaba NO_SOPORTADA estrecho vs ensanchado SIN FIJAR EL DENOMINADOR.
# Ensanchar el extractor mueve citas de NO_EVALUABLE a evaluable, y esas entran casi todas
# como NO_SOPORTADA, asi que el recuento SUBE sin que nada empeore.  El control disparo y
# tenia razon: la monotonia solo vale A DENOMINADOR FIJO (Patron 509, eje EXCLUSIONES).
# Arreglo: medir la monotonia SOLO sobre las citas evaluables con el extractor ESTRECHO.
r, det = medir(False)
r2, _  = medir(True, soloev=True)
print(f"{'grupo':10s} {'SOPORTADA':>10s} {'NO_SOPORTADA':>13s} {'NO_EVALUABLE':>13s} {'evaluables':>11s} {'% rotas':>8s}")
for g in ('PREPENDE','APENDA'):
    s, ns, ne = r[(g,'SOPORTADA')], r[(g,'NO_SOPORTADA')], r[(g,'NO_EVALUABLE')]
    ev = s+ns
    print(f"{g:10s} {s:10d} {ns:13d} {ne:13d} {ev:11d} {ns/ev*100 if ev else 0:7.1f}%")
# Patron 517: monotonia -- ensanchar lo que cuenta como token solo puede BAJAR las NO_SOPORTADA
for g in ('PREPENDE','APENDA'):
    a, b = r[(g,'NO_SOPORTADA')], r2[(g,'NO_SOPORTADA')]
    print(f"  monotonia {g} (denominador FIJO al estrecho): estrecho={a} ensanchado={b} -> {'OK' if b <= a else 'ROTA'}")
    assert b <= a, f"MONOTONIA ROTA en {g}"
print("\npor fichero CITANTE, de las NO_SOPORTADA hacia los que PREPENDEN:")
c = collections.Counter(o for g,o,i,d,n,t,tk in det if g=='PREPENDE')
for k,v in c.most_common(): print(f"  {k:26s} {v}")
print("\npor fichero CITADO:")
c2 = collections.Counter(d for g,o,i,d,n,t,tk in det if g=='PREPENDE')
for k,v in c2.most_common(): print(f"  {k:26s} {v}")
print("\n5 ejemplos (PREPENDE):")
for g,o,i,d,n,t,tk in [x for x in det if x[0]=='PREPENDE'][:5]:
    print(f"  {o}:{i} cita {d}:{n}")
    print(f"      tokens={tk}")
    print(f"      linea citada HOY = «{t}»")
print("\nFIN")

# --- muestra DETERMINISTA para adjudicacion A MANO (190-P1) del suelo de APENDA ---
ap = [x for x in det if x[0]=='APENDA']
print(f"\n== muestra para adjudicar a mano: 12 de {len(ap)} NO_SOPORTADA hacia los que APENDAN ==")
paso = max(1, len(ap)//12)
for g,o,i,d,n,t,tk in ap[::paso][:12]:
    print(f"\n  CITANTE {o}:{i}")
    print(f"    cita      {d}:{n}")
    print(f"    tokens    {tk}")
    print(f"    linea HOY «{t}»")
print("\nFIN MUESTRA")
