#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""198-P1 (nominacion 1 de la 197): REPARAR las citas de desfase constante.

`Patron 521` midio en el grupo APENDA: moda +3 y 63,8 % dentro de +-4.  `desfase197.py` MIDE
y no reescribe; no habia en el arbol ningun instrumento que corrija una cita.  Este lo hace.

REGLA DE REPARACION, sellada:
  para cada cita `fichero:NN` rota del grupo APENDA, se busca el token MAS ESPECIFICO de la
  linea citante dentro de la VENTANA [NN-5, NN+5] del fichero citado.  Si aparece en una sola
  linea K de esa ventana, la cita se reescribe a K.  Si aparece en varias, se toma la MAS
  CERCANA a NN y se marca AMBIGUA en el log.  Si no aparece, NO SE TOCA.

POR QUE NO CAMBIA NINGUN OTRO NUMERO DE LINEA: la reescritura sustituye un numero por otro
DENTRO de la misma linea; no inserta ni borra lineas, asi que los demas loci siguen validos.
Verificado en la corrida: el recuento de lineas de cada fichero es identico antes y despues.

ALCANCE DECLARADO: solo el grupo APENDA.  El grupo PREPENDE esta SATURADO al 98,6 %
(`Patron 522`) y el sobre lo deja FUERA de toda cota de esta pasada.
CERO RED."""
import os, re, subprocess, collections, sys
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

CONT = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
        'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md']
PREP = {'agents/trending.md','repos/trending.md'}
VENTANA = 5
cita  = re.compile(r'((?:agents|repos|verticals|intel|compose)/[A-Za-z0-9_./-]+\.md):(\d+)')
tok_bt = re.compile(r'`([^`]{3,60})`'); tok_gu = re.compile(r'\u00ab([^\u00bb]{3,80})\u00bb')
def norm(s):                                    # <-- LITERAL de soporte197.py:16
    s = re.sub(r'[*`_~\[\]\u00ab\u00bb]','',s); return re.sub(r'\s+',' ',s).lower()
def tokens(ln):                                 # <-- LITERAL de soporte197.py:18 (version estrecha)
    out = []
    for t in tok_bt.findall(ln) + tok_gu.findall(ln):
        t = t.strip()
        if cita.search(t): continue
        if re.fullmatch(r'\d{2,3}-[PDGFR]\d+', t): continue
        if re.fullmatch(r'Patr\u00f3n \d+|Receta [\w-]+', t): continue
        if len(t) >= 3: out.append(t)
    return out

# ---------- CONTROLES ESCRITOS A MANO, MISMA CORRIDA (189-D1, 196-D1) ----------
print("== controles escritos a mano, misma corrida ==")
def buscar(tk, lineas_norm, nn):
    """devuelve (K, n_candidatos) dentro de la ventana, o (None, 0)."""
    lo, hi = max(1, nn - VENTANA), min(len(lineas_norm), nn + VENTANA)
    for t in sorted(tk, key=len, reverse=True):
        nt = norm(t)
        hits = [k for k in range(lo, hi + 1) if nt in lineas_norm[k-1]]
        if hits: return min(hits, key=lambda h: abs(h - nn)), len(hits)
    return None, 0
fake = [norm(x) for x in ['nada','nada','nada','| `CatoLynx/pyIBISv2` | MIT |','nada']]
k_pos, n_pos = buscar(['CatoLynx/pyIBISv2'], fake, 1)          # token a +3 de la linea citada
assert k_pos == 4, f"CTL+ ROTO: hallado {k_pos}, esperaba 4"
k_neg, _ = buscar(['ESTE-TOKEN-NO-ESTA'], fake, 1)
assert k_neg is None, f"CTL- ROTO: hallo {k_neg} para un token ausente"
print(f"  CTL+ token a +3 dentro de la ventana -> K = {k_pos}            (debe 4)")
print(f"  CTL- token AUSENTE                   -> K = {k_neg}         (debe None)")
k_far, _ = buscar(['CatoLynx/pyIBISv2'], fake + [norm('x')]*20, 20)   # fuera de la ventana
assert k_far is None, f"CTL-2 ROTO: la ventana de +-5 alcanzo un token a 16 lineas"
print(f"  CTL-2 token a 16 lineas (fuera de +-5) -> K = {k_far}       (debe None)")
print("  los tres controles PASAN\n")

L = {f: open(f, encoding='utf-8', errors='replace').read().splitlines() for f in CONT}
N = {f: [norm(x) for x in L[f]] for f in CONT}
LINEAS_ANTES = {f: len(L[f]) for f in CONT}

repar = collections.defaultdict(list)   # fichero citante -> [(linea, dest, nn, k)]
amb = sinhallar = noeval = 0
dist = collections.Counter()
for o in CONT:
    for i, ln in enumerate(L[o], 1):
        for dest, n in cita.findall(ln):
            if dest not in CONT or dest in PREP: continue     # ALCANCE: solo APENDA
            tk = tokens(ln)
            if not tk: noeval += 1; continue
            nn = int(n); ls = N[dest]
            if 1 <= nn <= len(ls) and any(norm(t) in ls[nn-1] for t in tk): continue  # ya SOPORTADA
            k, ncand = buscar(tk, ls, nn)
            if k is None: sinhallar += 1; continue
            if ncand > 1: amb += 1
            dist[k - nn] += 1
            repar[o].append((i, dest, nn, k))

tot = sum(len(v) for v in repar.values())
print(f"citas rotas del grupo APENDA con token localizable en +-{VENTANA}: {tot}")
print(f"  de ellas AMBIGUAS (el token aparece >1 vez en la ventana): {amb}")
print(f"  rotas SIN token en la ventana (no se tocan)              : {sinhallar}")
print(f"\nreparto del desfase hallado (debe concentrarse en +3 si `Patron 521` acierta):")
for d, c in sorted(dist.items(), key=lambda x: -x[1]):
    print(f"   {d:+3d}  {c:4d}  {c/tot*100:5.1f}%")

if '--aplicar' not in sys.argv:
    print("\n(ensayo: NO se ha escrito nada.  Re-correr con --aplicar)")
    print("\nFIN")
    raise SystemExit

# ---------- APLICAR ----------
for o, lista in repar.items():
    ls = L[o]
    porlinea = collections.defaultdict(list)
    for i, dest, nn, k in lista: porlinea[i].append((dest, nn, k))
    for i, cambios in porlinea.items():
        ln = ls[i-1]
        for dest, nn, k in cambios:
            viejo, nuevo = f"{dest}:{nn}", f"{dest}:{k}"
            # sustitucion ANCLADA: el numero no debe seguir con mas digitos
            ln2 = re.sub(re.escape(viejo) + r'(?!\d)', nuevo, ln, count=1)
            assert ln2 != ln or viejo == nuevo, f"SUSTITUCION FALLIDA en {o}:{i} ({viejo})"
            ln = ln2
        ls[i-1] = ln
    open(o, 'w', encoding='utf-8').write('\n'.join(ls) + '\n')
    print(f"  reescrito {o}: {len(lista)} citas en {len(porlinea)} lineas")

# control de integridad: NINGUN fichero cambia de numero de lineas
print("\ncontrol de integridad (el recuento de lineas NO puede cambiar):")
for f in CONT:
    ahora = len(open(f, encoding='utf-8', errors='replace').read().splitlines())
    estado = 'OK' if ahora == LINEAS_ANTES[f] else 'ROTO'
    assert ahora == LINEAS_ANTES[f], f"{f}: {LINEAS_ANTES[f]} -> {ahora}"
    print(f"  {f:26s} {LINEAS_ANTES[f]:6d} -> {ahora:6d}  {estado}")
print(f"\ncitas reescritas: {tot}")
print("\nFIN")
