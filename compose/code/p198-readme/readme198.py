#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""198-P5 (nominacion 6 de la 197): UN INSTRUMENTO que compruebe el `README.md`,
porque la costumbre ya fallo dos veces (46 pasadas de desfase en la 190, 0 en la 191,
5 OTRA VEZ en la 197).

EL PROBLEMA DE MEDIDA, y como se resuelve sin historia:
  el clon es `--depth 1` (197, «no hay historia»), asi que NO se puede preguntar al log
  que decia el README en la pasada 190.  Pero el README **PREPENDE y no borra**, asi que
  EL PROPIO README ES SU REGISTRO: un bloque `## Estado al ... (pasada NN)` existe si y
  solo si la pasada NN prepuso.  El desfase que vio la pasada N es entonces
        desfase(N) = N - max{bloque b : b < N} - 1
  es decir, CUANTAS PASADAS quedaron sin prepender entre el bloque mas reciente y N.

FRONTERA DERECHA DECLARADA (190-D1): la reconstruccion vale porque el README no borra
bloques.  Si una pasada hubiera prepuesto y otra posterior hubiera BORRADO su bloque, la
serie leeria ese hueco como «nunca prepuso» y el desfase saldria MAYOR del real.  No es
comprobable desde un clon sin historia y se declara como supuesto, no como hecho.
CERO RED."""
import re, os, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

BLOQUE = re.compile(r'^## Estado al \d{4}-\d{2}-\d{2} \(pasada (\d+)\)\s*$')

def bloques(path='README.md'):
    out = []
    for i, ln in enumerate(open(path, encoding='utf-8').read().splitlines(), 1):
        m = BLOQUE.match(ln)
        if m: out.append((int(m.group(1)), i))
    return out

def desfase(N, bs):
    """pasadas que quedaron SIN prepender entre el bloque mas reciente anterior a N y N."""
    previos = [b for b, _ in bs if b < N]
    if not previos: return None
    return N - max(previos) - 1

# ---------- CONTROLES ESCRITOS A MANO, MISMA CORRIDA (189-D1, 196-D1) ----------
# Jamas tomados del dato: las dos listas de bloques son literales de esta funcion.
print("== controles escritos a mano, misma corrida ==")
ctl_pos = [(10, 1), (11, 2)]           # la pasada 11 prepuso justo detras de la 10
ctl_neg = [(10, 1), (17, 2)]           # entre la 10 y la 17 se saltaron 6
assert desfase(11, ctl_pos) == 0, f"CTL+ ROTO: {desfase(11, ctl_pos)} != 0"
assert desfase(17, ctl_neg) == 6, f"CTL- ROTO: {desfase(17, ctl_neg)} != 6"
print(f"  CTL+ bloques {ctl_pos} -> desfase(11) = {desfase(11, ctl_pos)}  (debe 0)")
print(f"  CTL- bloques {ctl_neg} -> desfase(17) = {desfase(17, ctl_neg)}  (debe 6)")
print("  los dos controles PASAN\n")

bs = bloques()
print(f"bloques `## Estado al AAAA-MM-DD (pasada NN)` hallados en README.md: {len(bs)}")
for b, ln in bs: print(f"    pasada {b:>4d}   README.md:{ln}")
# 184-D1: toda ruta declarada se comprueba con ls
assert os.path.exists('README.md'), "README.md NO EXISTE"

print("\n== la serie 140-197, reconstruida del propio README ==")
print(f"{'pasada':>7s} {'bloque previo':>14s} {'desfase':>8s}  {'prepuso?':>9s}")
conpre = {b for b, _ in bs}
serie = {}
for N in range(140, 198):
    d = desfase(N, bs)
    serie[N] = d
    if d is None: continue
    prev = max(b for b, _ in bs if b < N)
    marca = 'SI' if N in conpre else '-'
    if d != 0 or N in conpre or N in (190, 191, 197):
        print(f"{N:7d} {prev:14d} {d:8d}  {marca:>9s}")

# ---------- LA COTA ----------
ESPERADO = {190: 46, 191: 0, 197: 5}
print("\n== 198-P5: reproduccion de los TRES desfases ya publicados ==")
ok = True
for N, esp in sorted(ESPERADO.items()):
    got = serie[N]
    v = 'OK' if got == esp else 'DISCREPA'
    if got != esp: ok = False
    print(f"  pasada {N}: publicado {esp:>3d}   instrumento {got if got is not None else 'None':>4}   {v}")
print(f"\n=== 198-P5: {'ACIERTO' if ok else 'REFUTADA'} (cota: los tres valores EXACTOS 46 / 0 / 5)")

# ---------- y lo que el instrumento dice de HOY, que es para lo que se nomino ----------
PASADA_ACTUAL = 198
prev = max(b for b, _ in bs if b < PASADA_ACTUAL)
d_hoy = PASADA_ACTUAL - prev - 1
print(f"\n== estado HOY, antes de que la 198 escriba nada ==")
print(f"  bloque mas reciente del README : pasada {prev}")
print(f"  pasada en curso                : {PASADA_ACTUAL}")
print(f"  desfase                        : {d_hoy}  -> {'AL DIA' if d_hoy == 0 else 'CADUCO'}")
print(f"  veredicto del guardia          : {'PASA' if d_hoy == 0 else 'FALLA -- la 198 debe prepender su bloque'}")
print("\nFIN")
