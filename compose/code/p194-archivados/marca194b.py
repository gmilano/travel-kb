#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`194-D3`: el vocabulario de marcas del primer detector (`archivad` a secas) INFRACUENTA.
`192-D1`: el vocabulario se comprueba contra lo que el corpus ALMACENA.
La propia KB ya habia medido este fallo: `repos/foundations.md:12010-12014` nombra
`duffelhq/duffel-api-ruby` (un `true` desnudo) y `hpi-epic/pricewars` («Dormida ~8 anos»).
Los dos estaban en mi lista de NUEVOS. CERO RED.
"""
import os, re, subprocess
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

# Vocabulario MEDIDO sobre lo que el corpus almacena, no inventado:
MARCA = re.compile(
    r'ARCHIVAD|archivad'            # la forma canonica
    r'|🔴\s*\*\*true\*\*|\|\s*true\s*\|'   # el `true` desnudo (duffel-api-ruby)
    r'|[Dd]ormid'                   # «Dormida ~8 anos» (pricewars)
    r'|abandonad|retirad|muerto|muerta|sin mantenimiento|inactiv'
    r'|espejo retirado|sucesor activo'
)
arch = []
for l in open('compose/code/p194-archivados/archived194.tsv'):
    c = l.rstrip('\n').split('\t')
    if c[0] == 'DATO' and len(c) > 2 and c[2] == 'true':
        arch.append((c[1], c[3] if len(c)>3 else '-', c[4] if len(c)>4 else '-'))

texto = open('repos/foundations.md', encoding='utf-8').read().splitlines()
ya, nuevos = [], []
for slug, push, lic in arch:
    rx = re.compile(r'(?<![A-Za-z0-9._/-])' + re.escape(slug) + r'(?![A-Za-z0-9._-])', re.I)
    filas = [(i+1, ln) for i, ln in enumerate(texto) if rx.search(ln) and ln.lstrip().startswith('|')]
    (ya if any(MARCA.search(ln) for _, ln in filas) else nuevos).append(
        (slug, push, lic, filas[0][0] if filas else 0, len(filas)))

print(f"archivados en el resto de 869 : {len(arch)}")
print(f"  YA marcados (vocab ESTRECHO): 31      <- primera medida")
print(f"  YA marcados (vocab MEDIDO)  : {len(ya)}      <- corregida")
print(f"  NUEVOS                      : {len(nuevos)}       <=== el numero HONESTO")
print("\n--- los NUEVOS de verdad ---")
for s,p,lic,ln,n in sorted(nuevos, key=lambda x:-x[4]):
    ref = f"repos/foundations.md:{ln}" if ln else "SIN FILA DE TABLA"
    print(f"  {ref:34s} {s:46s} push={p[:10]} lic={lic} filas={n}")
with open('compose/code/p194-archivados/nuevos194b.tsv','w') as o:
    o.write("slug\tpushed_at\tspdx\tlinea\tfilas\n")
    for s,p,lic,ln,n in sorted(nuevos): o.write(f"{s}\t{p}\t{lic}\t{ln}\t{n}\n")
print(f"\n>>> 194-P4 sigue puntuando sobre el TOTAL: 15 + {len(arch)} = {15+len(arch)}")
print(f">>> descubrimientos HONESTOS de esta pasada: {len(nuevos)}")
