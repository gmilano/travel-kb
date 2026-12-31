# 155-P2 -- EL FALSADOR, en la MISMA corrida que el arreglo. CERO RED.
# Compara v4.1 contra v4.2 sobre TODOS los cuerpos en disco. Un cambio que no sea
# `nvaccess/nvda` es una REGRESION hasta que se lea el cuerpo y se demuestre lo contrario.
import importlib.util, glob, os, sys
spec = importlib.util.spec_from_file_location('v42', os.path.join(os.path.dirname(os.path.abspath(__file__)),'lector_v4_2_155.py'))
v42 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v42)
v41 = v42.v41
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DIRS = ['p150-concesion/cuerpos','p151-ambito/cuerpos151','p152-fecha/cuerpos152',
        'p152-fecha/cuerpos_nuevos','p153-grafias/cuerpos153','p154-dos-canales/cuerpos154']
cuerpos = [p for d in DIRS for p in sorted(glob.glob(os.path.join(BASE, d, '*'))) if os.path.isfile(p)]
print("cuerpos en disco: %d" % len(cuerpos))

gpl = cambia = disparos = 0
filas = []
for p in cuerpos:
    f1, _, _ = v41.fam_of_v4(p)
    f2, _, _, via = v42.fam_of_v4_2(p)
    if f1.startswith(('GPL','LGPL','AGPL')): gpl += 1
    if via != 'v4.1': disparos += 1
    if f1 != f2:
        cambia += 1
        filas.append((os.path.basename(p), f1, f2, via))

print("cuerpos de familia GPL/LGPL/AGPL (el universo del falsador): %d" % gpl)
print("cuerpos donde la REGLA NUEVA dispara: %d" % disparos)
print("cuerpos que CAMBIAN de veredicto: %d" % cambia)
print()
for n, a, b, via in filas:
    print("  %-52s %-20s -> %-22s [%s]" % (n[:52], a, b, via))

# --- EL FALSADOR explicito: los verbatim que la 153 dejo SIN disparar siguen sin disparar ---
ya = [p for p in cuerpos if 'or-later' in v41.fam_of_v4(p)[0]]
nuevos = [p for p in cuerpos if 'or-later' not in v41.fam_of_v4(p)[0] and 'or-later' in v42.fam_of_v4_2(p)[0]]
print("\nFALSADOR")
print("  ya eran `-or-later` con v4.1            : %d" % len(ya))
print("  pasan a `-or-later` SOLO con v4.2       : %d" % len(nuevos))
for p in nuevos: print("      + %s" % os.path.basename(p))
perdidos = [p for p in ya if 'or-later' not in v42.fam_of_v4_2(p)[0]]
print("  PIERDEN el `-or-later` (regresion dura) : %d" % len(perdidos))
for p in perdidos: print("      - %s" % os.path.basename(p))

# --- CONTROL POSITIVO y NEGATIVO, misma corrida, mismo codigo (89-D2 de retail) ---
print("\nCONTROLES (misma corrida, mismo codigo)")
pos = os.path.join(BASE,'p154-dos-canales/cuerpos154/nvaccess_nvda__master__copying.txt')
print("  POSITIVO nvda  -> %s  [%s]" % (v42.fam_of_v4_2(pos)[0], v42.fam_of_v4_2(pos)[3]))
# negativo: un GPL verbatim cualquiera, de familia GPL, que NO declara autoridad
neg = [p for p in cuerpos if v41.fam_of_v4(p)[0] == 'GPL-2.0' and p != pos]
if neg:
    q = neg[0]
    print("  NEGATIVO %-28s -> %s  [%s]" % (os.path.basename(q)[:28], v42.fam_of_v4_2(q)[0], v42.fam_of_v4_2(q)[3]))
print("  cuerpos con frase de AUTORIDAD en los primeros 2.000 B: %d" %
      sum(1 for p in cuerpos if v42.cabecera_autoritativa(p) is not None))
