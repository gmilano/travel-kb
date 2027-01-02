#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""197-P5 (nominacion 6 de la 196): arreglar la METRICA de huerfanas, no las filas.
`verifica192.py` DECLARA en su cabecera que el defecto es la fila de CATALOGO pero su codigo
solo comprueba `ln.startswith("|")`: la prueba de catalogo NO ESTA IMPLEMENTADA.  Aqui se
implementa: una fila es de CATALOGO solo si la CABECERA DE SU TABLA no tiene columna de
Veredicto/Causa/Significa.  Todo lo demas es COPIA LITERAL de verifica196.py (192-D6).
GUARDIA SELLADA: aborta si las filas de MAPA dejan de ser 142.  CERO RED."""
import subprocess, os, re
root = subprocess.run(["git","rev-parse","--show-toplevel"],capture_output=True,text=True).stdout.strip(); os.chdir(root)
ALC = ["agents/top.md","repos/foundations.md","verticals/solutions.md","compose/patterns.md"]
def P(s): return re.compile(re.escape(s)+r'(?![A-Za-z0-9._-])', re.IGNORECASE)
pares = [(l.split("\t")[1], l.split("\t")[2]) for l in
         open("compose/code/p192-renombrados/correcciones192.tsv",encoding="utf-8").read().splitlines()[1:]
         if len(l.split("\t")) > 2]

SEP = re.compile(r'^\|[\s:|-]+\|\s*$')
MEDIDA = re.compile(r'veredicto|causa|significa|caso medido|grafía|grafia', re.IGNORECASE)

def cabeceras(f):
    """linea -> cabecera de la tabla a la que pertenece. Una cabecera es una fila `|` cuya
    SIGUIENTE linea es un separador `|---|`."""
    ls = open(f, encoding="utf-8").read().splitlines()
    cab = {}; actual = None
    for i, ln in enumerate(ls, 1):
        if ln.startswith("|") and i < len(ls) and SEP.match(ls[i]): actual = ln
        elif not ln.startswith("|") and ln.strip() == '': actual = actual   # la tabla sigue
        elif not ln.startswith("|") and ln.strip() != '': actual = None      # prosa: corta la tabla
        cab[i] = actual
    return ls, cab

# ---- CONTROLES ESCRITOS A MANO, MISMA CORRIDA (189-D1, 196-D1) ----
print("== controles escritos a mano, misma corrida ==")
cab_cat = "| Nombre del repositorio | Licencia | Estrellas | Descripción |"
cab_med = "| Grafía | raw | refs | search | Veredicto |"
assert not MEDIDA.search(cab_cat), "CONTROL ROTO: una cabecera de CATALOGO clasificada como medida"
assert MEDIDA.search(cab_med),     "CONTROL ROTO: una cabecera de MEDIDA no detectada"
print(f"  CTL+ cabecera de CATALOGO -> CATALOGO  (debe CATALOGO)")
print(f"  CTL- cabecera de MEDIDA   -> MEDIDA    (debe MEDIDA)")
print("  los dos controles PASAN\n")

huerfanas = []; pareadas = 0; descartadas = []
for f in ALC:
    ls, cab = cabeceras(f)
    for v, n in pares:
        pv, pn = P(v), P(n)
        for i, ln in enumerate(ls, 1):
            if ln.startswith("|") and pv.search(ln):
                if pn.search(ln): pareadas += 1
                else:
                    c = cab.get(i)
                    if c is None or MEDIDA.search(c):
                        descartadas.append((f, i, v, c))          # <-- LA PRUEBA QUE FALTABA
                    else:
                        huerfanas.append((f, i, v, ln[:140], c))
print(f"filas de MAPA (muerto + sucesor en la misma fila): {pareadas}")
assert pareadas == 142, f"GUARDIA SELLADA REVENTADA: MAPA={pareadas}, debe ser 142"
print(f"  guardia sellada: MAPA == 142 OK (bajar las huerfanas rompiendo el pareado seria mover la porteria)")
print(f"\nfilas descartadas por la PRUEBA DE CATALOGO (viven en tabla de MEDIDA o fuera de tabla): {len(descartadas)}")
for f, i, v, c in descartadas:
    print(f"  ✅ {f}:{i} ({v})")
    print(f"        cabecera: {str(c)[:118]}")
print(f"\nfilas HUERFANAS que SOBREVIVEN a la prueba: {len(huerfanas)}")
for f, i, v, ln, c in huerfanas:
    print(f"  🔴 {f}:{i} ({v}) {ln}")
    print(f"        cabecera: {str(c)[:118]}")
g = len({v for _,_,v,_,_ in huerfanas})
print(f"\n=== 197-P5: GRUPOS huerfanos tras anadir la prueba de catalogo = {g}  (cota: = 0) -> {'ACIERTO' if g==0 else 'REFUTADA'}")
print("FIN")
