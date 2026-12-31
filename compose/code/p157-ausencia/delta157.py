# -*- coding: utf-8 -*-
# 157 -- CANAL NUEVO: el EXCESO DE TAMANO sobre el texto canonico de la familia.
#
# De donde sale: `arielff3/br-health-kit` publica un `LICENSE` de 1.596 B cuyo texto es MIT
# (1.070 B canonico) MAS 526 B de clausula de ACOTACION del dato. El canal de FRASES lo
# encontro, pero encontro tambien 23 falsos de boilerplate de SEIS familias distintas.
# El exceso de tamano no necesita frases: si el titulo nombra una familia cuyo texto canonico
# tiene tamano FIJO y el fichero mide MAS, algo se le ha anadido.
#
# LIMITE DECLARADO: MIT y BSD NO tienen tamano fijo (la linea de copyright varia con el nombre
# del titular), asi que para esas dos el canal da un UMBRAL, no una igualdad. Para Apache-2.0,
# GPL, AGPL, LGPL y CC el tamano SI es fijo.
import os, re, sys

CANON = {                      # familia -> (tamano canonico, patron de TITULO)
    "Apache-2.0": (11357, r"Apache License"),
    "GPL-3.0":    (35149, r"GNU GENERAL PUBLIC LICENSE"),
    "AGPL-3.0":   (34523, r"GNU AFFERO GENERAL PUBLIC LICENSE"),
    "LGPL-3.0":   ( 7652, r"GNU LESSER GENERAL PUBLIC LICENSE"),
    "GPL-2.0":    (18092, r"GNU GENERAL PUBLIC LICENSE"),
    "MIT":        ( 1070, r"MIT License"),
}
MARGEN = {"MIT": 300}          # MIT: margen por el largo del titular. Las demas: 0.

raiz = sys.argv[1] if len(sys.argv) > 1 else "compose/code"
filas = []
for dp, dn, fn in os.walk(raiz):
    if "cuerpos" not in os.path.basename(dp):
        continue
    for f in sorted(fn):
        p = os.path.join(dp, f)
        try:
            b = open(p, "rb").read()
        except OSError:
            continue
        cab = b[:4000].decode("utf-8", "replace")
        for fam, (sz, pat) in CANON.items():
            if re.search(pat, cab, re.I):
                exceso = len(b) - sz
                if exceso > MARGEN.get(fam, 0):
                    filas.append((exceso, fam, len(b), sz, p))
                break
filas.sort(reverse=True)
print("exceso_B\tfamilia\tfichero_B\tcanonico_B\truta")
for e, fam, n, sz, p in filas:
    print("%d\t%s\t%d\t%d\t%s" % (e, fam, n, sz, p))
print("\n-- %d cuerpos con exceso sobre el canonico --" % len(filas))
