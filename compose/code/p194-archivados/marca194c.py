#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`194-P4`, medida FINAL del reparto ya-marcado / nuevo. CERO RED.
Historia de los defectos propios, declarada:
  `194-D3`  vocabulario ESTRECHO (`archivad` solo) => 31 marcados / 10 nuevos.
            Infracuenta: la KB ya nombraba los dos casos en repos/foundations.md:12010-12014
            (`duffelhq/duffel-api-ruby` con un `true` desnudo; `hpi-epic/pricewars`, «Dormida»).
  `194-D4`  al ENSANCHAR el vocabulario se perdio `re.I`, y `Archivado.` (mayuscula inicial,
            repos/foundations.md:863) dejo de casar => `songyouwei/ABSA-PyTorch` salio como NUEVO
            estando marcado. Arreglar un eje rompio otro EN SILENCIO.
Aqui: vocabulario ANCHO **y** `re.I`, con CONTROLES de las tres grafias en la misma corrida.
"""
import os, re, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

MARCA = re.compile(
    r'archivad'
    r'|🔴\s*\*\*true\*\*|\|\s*true\s*\|'
    r'|dormid|abandonad|retirad|muerto|muerta|sin mantenimiento|inactiv'
    r'|espejo retirado|sucesor activo', re.I)

# --- CONTROLES EN LA MISMA CORRIDA (189-D1): 3 positivos de grafias DISTINTAS + 1 negativo ---
CTL = [('| ... | **Archivado.** 516 forks. |', True,  'mayuscula inicial (194-D4)'),
       ('| ... | 🔴 **true** |',               True,  'true desnudo (194-D3)'),
       ('| ... | Dormida ~8 anos |',           True,  'dormida (194-D3)'),
       ('| ... | MIT | 2112 | 2023-06-12 |',   False, 'negativo: fila sin marca')]
print("== CONTROLES ==")
for txt, esp, nota in CTL:
    got = bool(MARCA.search(txt))
    assert got == esp, f"CONTROL ROTO: {nota} -> {got}, esperaba {esp}"
    print(f"  {'+' if esp else '-'} {nota:34s} OK")
print("3 positivos de grafias distintas + 1 negativo, misma corrida\n")

arch = []
for l in open('compose/code/p194-archivados/archived194.tsv'):
    c = l.rstrip('\n').split('\t')
    if c[0]=='DATO' and len(c)>2 and c[2]=='true':
        arch.append((c[1], c[3] if len(c)>3 else '-', c[4] if len(c)>4 else '-'))
texto = open('repos/foundations.md', encoding='utf-8').read().splitlines()
ya, nuevos = [], []
for slug, push, lic in arch:
    rx = re.compile(r'(?<![A-Za-z0-9._/-])'+re.escape(slug)+r'(?![A-Za-z0-9._-])', re.I)
    filas = [(i+1, ln) for i, ln in enumerate(texto) if rx.search(ln) and ln.lstrip().startswith('|')]
    (ya if any(MARCA.search(ln) for _, ln in filas) else nuevos).append(
        (slug, push, lic, filas[0][0] if filas else 0, len(filas)))

print(f"archivados en el resto de 869      : {len(arch)}")
print(f"  YA marcados en su propia fila    : {len(ya)}  ({100.0*len(ya)/len(arch):.1f} %)")
print(f"  NUEVOS                           : {len(nuevos)}   <=== descubrimientos HONESTOS")
print("\n--- los NUEVOS ---")
for s,p,lic,ln,n in sorted(nuevos, key=lambda x:(-x[4], x[0])):
    ref = f"repos/foundations.md:{ln}" if ln else "SIN FILA DE TABLA"
    print(f"  {ref:32s} {s:46s} push={p[:10]:10s} lic={lic:14s} filas={n}")
with open('compose/code/p194-archivados/nuevos194_final.tsv','w') as o:
    o.write("slug\tpushed_at\tspdx\tlinea\tfilas\n")
    for s,p,lic,ln,n in sorted(nuevos): o.write(f"{s}\t{p}\t{lic}\t{ln}\t{n}\n")
print(f"\n>>> 194-P4 NUMERO SELLADO (total sobre 1.169) = 15 + {len(arch)} = {15+len(arch)}")
