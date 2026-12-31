# -*- coding: utf-8 -*-
"""152-P4: adjudica con lector_v4_151 los cuerpos cacheados por cachea152.sh.
Incluye el control POSITIVO (odoo/odoo debe dar LGPL-3.0) en la MISMA corrida. CERO RED NUEVA."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "p151-ambito"))
import lector_v4_151 as L
d = os.path.join(os.path.dirname(__file__), "cuerpos152")
for f in sorted(os.listdir(d)):
    p = os.path.join(d, f)
    try:
        fams = L.familias_v4(p)
    except Exception as e:
        fams = [("ERROR_" + type(e).__name__, str(e)[:40])]
    sz = os.path.getsize(p)
    print("%-52s %7dB  %s" % (f, sz, fams))
