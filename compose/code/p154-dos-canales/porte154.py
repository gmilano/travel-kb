# 154-P4 -- CERO RED. Re-lee los 408 cuerpos en disco con v3 (viejo) y v4.1 (nuevo) y difiere.
import sys, os, glob
sys.path.insert(0, 'p150-concesion'); sys.path.insert(0, 'p153-grafias')
from lector_v3_150 import fam_of_v3 as fam_v3
from lector_v4_1_153 import familias_v4

DIRS = ['p150-concesion/cuerpos','p151-ambito/cuerpos151','p152-fecha/cuerpos152',
        'p152-fecha/cuerpos_nuevos','p153-grafias/cuerpos153','p154-dos-canales/cuerpos154']
cuerpos = []
for d in DIRS:
    cuerpos += sorted(glob.glob(os.path.join(d, '*')))
cuerpos = [c for c in cuerpos if os.path.isfile(c)]
print("cuerpos leidos: %d" % len(cuerpos))

dif = []
for p in cuerpos:
    try:
        _r = fam_v3(p)
        v3 = _r[0] if isinstance(_r, tuple) else _r
    except Exception as e:
        v3 = "ERROR_V3:%s" % type(e).__name__
    try:
        fs = familias_v4(p)
        v4 = "|".join("%s" % a for a, b in fs) if fs else "SIN_FAMILIA"
    except Exception as e:
        v4 = "ERROR_V4:%s" % type(e).__name__
    v3s = v3 if isinstance(v3, str) else str(v3)
    if v3s != v4:
        dif.append((p, v3s, v4))

print("cuerpos cuyo veredicto CAMBIA: %d de %d" % (len(dif), len(cuerpos)))
with open('p154-dos-canales/porte154.tsv','w') as f:
    for p, a, b in dif:
        f.write("%s\t%s\t%s\n" % (os.path.basename(p), a, b))
from collections import Counter
print("\n=== reparto de los cambios (v3 -> v4.1) ===")
for k, n in Counter((a, b) for _, a, b in dif).most_common(25):
    print("%4d  %-28s -> %s" % (n, k[0][:28], k[1][:40]))
