#!/usr/bin/env python3
# pasada 196 -- 196-P1, apoyo. Clasifica los 6 loci de la nominacion 3 en CATALOGO vs DOCUMENTACION.
# Regla declarada: una fila es de CATALOGO si la CABECERA de su tabla nombra columnas de catalogo
# (licencia/estrellas/descripcion de un repo que se RECOMIENDA) y la fila NO vive bajo una seccion
# fechada de pasada ni bajo un `Patron NNN`.  184-D1: toda ruta se comprueba con sed -n.
import subprocess, os, re
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())
LOCI = [("repos/foundations.md",12711),("repos/foundations.md",12712),("repos/foundations.md",13336),
        ("agents/top.md",10897),("compose/patterns.md",23848),("compose/patterns.md",25641)]
for f,n in LOCI:
    L = open(f,encoding='utf-8').read().splitlines()
    assert n <= len(L), f"184-D1: {f}:{n} NO EXISTE"      # aborta si la ruta no existe
    fila = L[n-1]
    # cabecera de la tabla = la fila '|' mas cercana por ARRIBA precedida de una linea no-'|'
    cab = None
    i = n-1
    while i>0 and L[i-1].lstrip().startswith('|'): i -= 1
    cab = L[i-1] if i-1>=0 else ''
    if cab.lstrip().startswith('|') is False and i < n-1: cab = L[i]
    # seccion: el encabezado mas cercano por arriba
    sec = next((L[k] for k in range(n-2,-1,-1) if re.match(r'^#+ ',L[k])), '')
    fechada = bool(re.search(r'pasada \d+|Patrón \d+|Patron \d+|20\d\d-\d\d-\d\d', sec))
    print(f"### {f}:{n}")
    print(f"  seccion : {sec[:110]}")
    print(f"  cabecera: {cab[:110]}")
    print(f"  fechada/patron: {fechada}")
    print(f"  CLASE   : {'DOCUMENTACION' if fechada else 'revisar cabecera a mano'}")
    print()
print("FIN 6 loci")
