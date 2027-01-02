#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""198-P2 (nominacion 2 de la 197): la prueba de huerfana es sobre el CONTENIDO DE LA FILA,
no sobre la CABECERA.

`verifica197.py` bajo de 4 grupos a 1 con la prueba de cabecera, y el grupo que sobrevive es
el CORRECTO DE DESCARTAR: sus dos filas DICEN de `yealexchen/flyai` que no existe. Pero sus
cabeceras (`| Que dice el canal hoy | ... |`, `| Posicion | Entidad | Citas | Que es |`) no
contienen ninguna palabra del vocabulario de medida, asi que ampliar ESE vocabulario hasta que
salga 0 seria AJUSTAR EL INSTRUMENTO AL RESULTADO (197-P5 lo dijo y por eso no lo hizo).

Lo que cambia aqui, y NADA MAS (192-D6: todo lo demas es copia LITERAL de verifica197.py):
se anade `fila_declara_inexistente()`, que pregunta si la PROPIA FILA declara que el slug no
existe o esta retirado.  Vocabulario tomado de las PALABRAS DEL FICHERO (Patron 520), medido
en 9 redacciones antes de escribirlo: «NO EXISTE» 14 filas, «no existe» 44, «retirado» 3,
«RETIRADO» 4, «inexistente» 5, «ninguna rama resuelve» 1, «citado como advertencia» 1,
«desmentido» 2, «DESMENTIDO» 1.

GUARDIA SELLADA heredada: aborta si las filas de MAPA dejan de ser 142.
PRECISION DECLARADA (Patron 523): el detector se corre sobre TODAS las filas candidatas y se
adjudica a mano, porque un detector que busca una PALABRA no mide un USO.
CERO RED."""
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

# ---- LA PRUEBA NUEVA: el CONTENIDO de la fila, no su cabecera (nominacion 2 de la 197) ----
# Vocabulario con las PALABRAS DEL FICHERO (Patron 520).  Anclado a que la fila AFIRME la
# ausencia, no a que la mencione de pasada.
INEXISTENTE = re.compile(
    r'no\s+existe|inexistente|retirad[oa]|desmentid[oa]|ninguna\s+rama\s+resuelve'
    r'|citad[oa]\s+como\s+advertencia', re.IGNORECASE)
def fila_declara_inexistente(ln):
    """True si la PROPIA FILA declara que el slug no existe / esta retirado."""
    return bool(INEXISTENTE.search(ln))

# ---- CONTROLES ESCRITOS A MANO, MISMA CORRIDA (189-D1, 196-D1) ----
print("== controles escritos a mano, misma corrida ==")
cab_cat = "| Nombre del repositorio | Licencia | Estrellas | Descripción |"
cab_med = "| Grafía | raw | refs | search | Veredicto |"
assert not MEDIDA.search(cab_cat), "CONTROL ROTO: una cabecera de CATALOGO clasificada como medida"
assert MEDIDA.search(cab_med),     "CONTROL ROTO: una cabecera de MEDIDA no detectada"
print(f"  CTL+ cabecera de CATALOGO -> CATALOGO  (debe CATALOGO)")
print(f"  CTL- cabecera de MEDIDA   -> MEDIDA    (debe MEDIDA)")
print("  los dos controles PASAN")
# controles ESCRITOS A MANO del detector nuevo (196-D1: jamas tomados del dato)
fila_pos = "| `x/y`, MIT | 🔴 **NO EXISTE.** `search/repositories` -> `422` | agents/top.md:1 |"
fila_neg = "| [odoo/odoo](https://github.com/odoo/odoo) | LGPL-3.0 | 47000 | ERP |"
assert fila_declara_inexistente(fila_pos), "CTL+ ROTO: una fila que DECLARA ausencia no se detecta"
assert not fila_declara_inexistente(fila_neg), "CTL- ROTO: una fila de catalogo detectada como ausencia"
print(f"  CTL+ fila que DECLARA ausencia -> detectada     (debe detectada)")
print(f"  CTL- fila de catalogo normal   -> no detectada  (debe no detectada)")
print("  los dos controles del detector nuevo PASAN\n")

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
                        descartadas.append((f, i, v, c, 'CABECERA de medida / fuera de tabla'))
                    elif fila_declara_inexistente(ln):
                        descartadas.append((f, i, v, c, 'LA FILA declara que el slug no existe'))
                    else:
                        huerfanas.append((f, i, v, ln[:140], c))
print(f"filas de MAPA (muerto + sucesor en la misma fila): {pareadas}")
assert pareadas == 142, f"GUARDIA SELLADA REVENTADA: MAPA={pareadas}, debe ser 142"
print(f"  guardia sellada: MAPA == 142 OK (bajar las huerfanas rompiendo el pareado seria mover la porteria)")
print(f"\nfilas descartadas por la PRUEBA DE CATALOGO (viven en tabla de MEDIDA o fuera de tabla): {len(descartadas)}")
import collections as _c
_por = _c.Counter(d[4] for d in descartadas)
for k, n in _por.most_common(): print(f"    por {k}: {n}")
for f, i, v, c, causa in descartadas:
    print(f"  ✅ {f}:{i} ({v})  [{causa}]")
    print(f"        cabecera: {str(c)[:118]}")
print(f"\nfilas HUERFANAS que SOBREVIVEN a la prueba: {len(huerfanas)}")
for f, i, v, ln, c in huerfanas:
    print(f"  🔴 {f}:{i} ({v}) {ln}")
    print(f"        cabecera: {str(c)[:118]}")
g = len({v for _,_,v,_,_ in huerfanas})
print(f"\n=== 198-P2: GRUPOS huerfanos tras anadir la prueba de CONTENIDO DE FILA = {g}  (cota: = 0) -> {'ACIERTO' if g==0 else 'REFUTADA'}")
print("FIN")
