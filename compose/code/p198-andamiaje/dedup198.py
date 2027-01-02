#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""198-P3 (nominacion 3 de la 197): colapsar las 5 claves de rama NO-DEFAULT y poner `re.I`.

192-D6 manda copiar LITERAL el des-duplicador para conservar la comparabilidad.  La nominacion
manda ademas que el ARREGLO entre en UNA COPIA NUEVA Y VERSIONADA.  Las dos cosas a la vez:
`repo()` se copia LITERAL (y se CORRE, para reproducir 564 en la misma corrida) y el arreglo
vive aparte en `repo_v2()`.

DISENO DE `repo_v2`, y por que NO es una lista de ramas:
  ampliar la alternacion `(main|master)` con `dev|develop|dev-2.x|20.0` seria AJUSTAR EL
  INSTRUMENTO AL RESULTADO -- las cuatro ramas salen de la nominacion, que las saco del dato.
  En su lugar: una clave se recorta SOLO SI el recorte produce un nombre QUE YA EXISTE en la
  poblacion (prueba de HERMANA).  Asi el recorte no puede inventar un nombre ni fundir dos
  repositorios en uno nuevo: solo puede unir una clave con una hermana ya presente.
  Frontera derecha declarada (190-D1): no recupera hermanas cuando NINGUNA de las dos grafias
  es la canonica (las dos llevarian sufijo), ni cuando el sufijo no va tras `__`.
CERO RED."""
import re, collections, os, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

def repo(n):                                     # <-- LITERAL de dedup651_195.py:12, sin tocar
    n = re.sub(r'__(main|master)__.*$', '', n)
    n = re.sub(r'__LICEN[CS]E.*$', '', n)
    n = re.sub(r'__COPYING.*$', '', n)
    n = re.sub(r'__(main|master)$', '', n)
    return n

def repo_v2(n, universo):
    """repo() + re.I (197-D5) + colapso de sufijo CON PRUEBA DE HERMANA."""
    n = re.sub(r'__(main|master)__.*$', '', n, flags=re.I)
    n = re.sub(r'__LICEN[CS]E.*$',      '', n, flags=re.I)
    n = re.sub(r'__COPYING.*$',         '', n, flags=re.I)
    n = re.sub(r'__(main|master)$',     '', n, flags=re.I)
    # colapso iterativo: quitar el ultimo segmento `__...` SOLO si deja un nombre YA EXISTENTE
    while '__' in n:
        cand = n.rsplit('__', 1)[0]
        if cand and cand in universo and cand != n: n = cand
        else: break
    return n

PREFIJO = re.compile(r'^(CTRL|ARB)_')
def es_andamiaje(n):                             # <-- LITERAL de excluye197.py:23
    if PREFIJO.match(n): return 'prefijo de control'
    if '_' not in n.strip('_'): return 'sin separador'
    return None

nombres = [l.split('\t')[0] for l in open('compose/code/p196-procedencia/poblacion196.tsv')]
assert len(nombres) == 651, f"DENOMINADOR ROTO: {len(nombres)} != 651"
dentro = [n for n in nombres if not es_andamiaje(n)]
assert len(dentro) == 644, f"LINEA BASE ROTA: entran {len(dentro)} != 644"

# el universo de nombres canonicos que la prueba de hermana puede consultar
UNIV = {repo(n) for n in dentro}

# ---------- CONTROLES ESCRITOS A MANO, MISMA CORRIDA (189-D1, 196-D1) ----------
print("== controles escritos a mano, misma corrida ==")
# CTL+ : una hermana REAL debe colapsar.  CTL- : dos repositorios DISTINTOS no deben fundirse.
ctl_pos = ("odoo_odoo__20.0", "odoo_odoo")
ctl_neg = ("itinero_routing", "itinero_GTFS")          # mismo owner, repos DISTINTOS
got_pos = repo_v2(ctl_pos[0], UNIV)
assert got_pos == ctl_pos[1], f"CTL+ ROTO: {ctl_pos[0]} -> {got_pos}, esperaba {ctl_pos[1]}"
got_neg = repo_v2(ctl_neg[0], UNIV)
assert got_neg != ctl_neg[1], f"CTL- ROTO: {ctl_neg[0]} se fundio con {ctl_neg[1]}"
print(f"  CTL+ {ctl_pos[0]:34s} -> {got_pos:24s} (debe colapsar a la hermana)")
print(f"  CTL- {ctl_neg[0]:34s} -> {got_neg:24s} (NO debe fundirse con {ctl_neg[1]})")
# Patron 488: el positivo se VERIFICA contra la poblacion antes de usarse
assert any(n.startswith('odoo_odoo__20.0') for n in dentro), "CTL+ NO VERIFICADO en la poblacion"
assert 'odoo_odoo' in UNIV, "CTL+ NO VERIFICADO: la hermana canonica no esta en el universo"
print("  los dos controles PASAN y el positivo esta verificado en la poblacion\n")

base  = len(UNIV)
claves_v2 = {n: repo_v2(n, UNIV) for n in dentro}
nuevo = len(set(claves_v2.values()))
print(f"repositorios des-duplicados con repo()    [linea base 197-P3] : {base}")
print(f"repositorios des-duplicados con repo_v2()                     : {nuevo}")
print(f"caida                                                        : {base - nuevo}")
assert nuevo <= base, "MONOTONIA ROTA: colapsar claves ha SUBIDO el recuento"
print(f"control de monotonia: {nuevo} <= {base} OK\n")

# ---- QUE colapso exactamente, adjudicable a mano (Patron 523: el detector declara su precision)
cambios = collections.defaultdict(list)
for n in dentro:
    a, b = repo(n), claves_v2[n]
    if a != b: cambios[(a, b)].append(n)
print(f"claves cuyo nombre canonico CAMBIA: {sum(len(v) for v in cambios.values())}")
# 198-D1: el rotulo v1 era `a in UNIV`, CIERTO POR CONSTRUCCION (a = repo(n)) -> rotulaba
# «FUNDE» las 8 claves cambiadas cuando la caida real es 5.  La pregunta correcta es si el
# DESTINO ya era clave repo() de OTRO miembro.
nf = nr = 0
for (a, b), ns in sorted(cambios.items()):
    otros = [n for n in dentro if repo(n) == b]
    if otros: nf += 1
    else:     nr += 1
    print(f"  {a:46s} -> {b:34s} "
          f"{('FUNDE (-1), destino ya tenia ' + str(len(otros)) + ' miembros') if otros else 'solo RENOMBRA (0), destino sin miembros'}")
    for n in ns: print(f"      miembro: {n}")
print(f"  reparto: FUNDEN {nf}  ·  solo RENOMBRAN {nr}  ·  conciliacion {base} - {nf} = {base-nf}")
assert base - nf == nuevo, f"NO CUADRA: {base}-{nf} != {nuevo}"

# las 7 claves NOMBRADAS en la nominacion 3, una por una
print("\n== las 7 claves nombradas en la nominacion 3 ==")
NOMBRADAS = ["OpenTripPlanner_OpenTripPlanner__dev-2.x", "hcengineering_platform__develop",
             "itinero_GTFS__develop", "odoo_odoo__20.0", "wiedehopf_readsb__dev",
             "rickstaa_awesome-adsb__license", "stormdotcom_MarineTrack__license"]
for k in NOMBRADAS:
    miembros = [n for n in dentro if repo(n) == k or n == k]
    v2 = repo_v2(k, UNIV)
    hermana = 'SI' if (k in UNIV and v2 != k) else 'NO'
    print(f"  {k:44s} repo_v2 -> {v2:30s} hermana_en_universo={hermana}  miembros={len(miembros)}")

print(f"\n=== 198-P3: des-duplicado con repo_v2 = {nuevo}  (cota: == 559) -> "
      f"{'ACIERTO' if nuevo == 559 else 'REFUTADA'}")
with open('compose/code/p198-andamiaje/dedup198.tsv','w',encoding='utf-8') as o:
    o.write("repositorio\tficheros\n")
    g = collections.defaultdict(list)
    for n in dentro: g[claves_v2[n]].append(n)
    for r, ns in sorted(g.items()): o.write(f"{r}\t{len(ns)}\n")
print("FIN")
