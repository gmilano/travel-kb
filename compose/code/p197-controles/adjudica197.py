#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P4: de los 30 instrumentos ejecutables de las pasadas 190-196 que nombran un control,
cuantos TOMAN SU CONTROL POSITIVO DEL DATO en vez de escribirlo a mano.
Regla sellada: TOMADO_DEL_DATO <=> la IDENTIDAD del positivo la elige el codigo en tiempo de
ejecucion a partir de la poblacion (next(), [0] sobre lista filtrada, 'primer miembro que
cumple', sort|head -1).  ESCRITO_A_MANO <=> la identidad es un LITERAL en el fuente.
El instrumento SENALA; la adjudicacion final es A MANO (190-P1) y se publica entera.
Controles ESCRITOS A MANO del propio adjudicador.  CERO RED."""
import os, re, subprocess, glob
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
fich = sorted(subprocess.run(
    "grep -lE 'CTL\\+|control positivo|CONTROL|POSITIVO' compose/code/p19[0-6]-*/*.py compose/code/p19[0-6]-*/*.sh 2>/dev/null",
    shell=True, capture_output=True, text=True).stdout.split())
assert len(fich) == 30, f"DENOMINADOR ROTO: {len(fich)} != 30"

# patrones de ELECCION EN TIEMPO DE EJECUCION, anclados (Patron 517)
RUNTIME = [
    (re.compile(r'\bnext\(\s*\(?[^)]*\bfor\b'),                 'next() sobre la poblacion'),
    (re.compile(r'for .*\bin\b.*:\s*$|for .* in .*; do'),        None),          # solo contexto
    (re.compile(r'(pos|ctl_pos|ctrl_pos)\s*=\s*[^\'"\n]*\[0\]'), '[0] sobre lista filtrada'),
    (re.compile(r'(pos|ctl_pos|ctrl_pos)\s*=\s*\w+\[0\]'),       '[0] sobre lista filtrada'),
    (re.compile(r'sort\s*\|\s*head\s*-1'),                       'sort | head -1'),
]
BREAK_POS = re.compile(r'(pos|ctl_pos|ctrl_pos)\s*=\s*.*;\s*break|(pos|ctl_pos|ctrl_pos)\s*=\s*\([^)]*\)\s*;\s*break')

# ---- CONTROLES ESCRITOS A MANO DEL PROPIO ADJUDICADOR (196-D1) ----
print("== controles escritos a mano del adjudicador, misma corrida ==")
m_mano = 'casos = [("BernardLeclerc_ARINC-424__master__LICENSE", "BernardLeclerc_ARINC-424")]'
m_dato = "pos = next((r for r in res if r['canal']=='TABLA'), None)"
assert not any(rx.search(m_mano) for rx,_ in RUNTIME if _), "CTL+ ROTO: un literal marcado como dato"
assert any(rx.search(m_dato) for rx,_ in RUNTIME if _), "CTL- ROTO: un next() no detectado"
print("  CTL+ literal escrito a mano  -> NO senalado  (correcto)")
print("  CTL- next() sobre poblacion  -> senalado     (correcto)")
print("  los dos controles del adjudicador PASAN\n")

senalados = []
for f in fich:
    src = open(f, encoding='utf-8', errors='replace').read()
    causas = set()
    for rx, nombre in RUNTIME:
        if nombre and rx.search(src): causas.add(nombre)
    if BREAK_POS.search(src) or re.search(r'(pos|ctl_pos)\s*=\s*\([^\n]*\)\s*;\s*break', src):
        causas.add('primer miembro que cumple (bucle + break)')
    # bucle que asigna el control y corta
    if re.search(r'for .*\n(?:.*\n){0,4}?\s*(pos|ctl_pos)\s*=\s*[^\n]*break', src):
        causas.add('primer miembro que cumple (bucle + break)')
    if causas: senalados.append((f, sorted(causas)))
print(f"instrumentos en la poblacion : {len(fich)}")
print(f"SENALADOS por el detector    : {len(senalados)}\n")
for f, c in senalados: print(f"  🔴 {f}\n       {'; '.join(c)}")
print(f"\nlimpios (no senalados): {len(fich)-len(senalados)}")
for f in fich:
    if f not in [x[0] for x in senalados]: print(f"  ✅ {f}")
print("\nFIN")
