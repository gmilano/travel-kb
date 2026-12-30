#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 129 (travel) -- `129-P2`: resolver `128-D6`. 7.047 o 7.048?

Esta KB publica DOS cifras y DOS huellas para el mismo cuerpo CC0:
  7.048 B / sha12 `a2010f343487`      7.047 B / sha12 `6d489af62926`
Cota: son UN cuerpo y el discriminante es el salto de linea final.
Prueba: sha256 del cuerpo cacheado CON y SIN `\n` final debe reproducir
las dos huellas publicadas. Cero red.
"""
import os, json, hashlib

R = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(R, "pasada128_cuerpos")
A, B = "a2010f343487", "6d489af62926"
def sha12(b): return hashlib.sha256(b).hexdigest()[:12]

res = {"cuerpos": [], "resumen": {}}
pareja = []
for n in sorted(os.listdir(C)):
    raw = open(os.path.join(C, n), "rb").read()
    con = raw if raw.endswith(b"\n") else raw + b"\n"
    sin = raw[:-1] if raw.endswith(b"\n") else raw
    e = {"fichero": n, "bytes_en_cache": len(raw),
         "bytes_con_salto": len(con), "bytes_sin_salto": len(sin),
         "sha12_con_salto": sha12(con), "sha12_sin_salto": sha12(sin),
         "sha12_tal_cual": sha12(raw)}
    e["reproduce_A_con_salto"] = e["sha12_con_salto"] == A
    e["reproduce_B_sin_salto"] = e["sha12_sin_salto"] == B
    res["cuerpos"].append(e)
    if e["reproduce_A_con_salto"] or e["reproduce_B_sin_salto"]:
        pareja.append(e)

n_ambas = sum(1 for e in res["cuerpos"]
              if e["reproduce_A_con_salto"] and e["reproduce_B_sin_salto"])
res["resumen"] = {
    "n_cuerpos": len(res["cuerpos"]),
    "n_reproducen_A_con_salto": sum(e["reproduce_A_con_salto"] for e in res["cuerpos"]),
    "n_reproducen_B_sin_salto": sum(e["reproduce_B_sin_salto"] for e in res["cuerpos"]),
    "n_reproducen_LAS_DOS_del_mismo_cuerpo": n_ambas,
    "A_7048": A, "B_7047": B}
json.dump(res, open(os.path.join(R, "pasada129_salto.json"), "w",
                    encoding="utf-8"), indent=1, ensure_ascii=False)

print("=== 129-P2  7.047 vs 7.048 ===")
for k, v in res["resumen"].items(): print("  %-42s %s" % (k, v))
print()
print("--- los cuerpos que reproducen alguna huella publicada ---")
for e in pareja[:12]:
    print("  %-58s cache=%d  con=%d/%s  sin=%d/%s" %
          (e["fichero"][:58], e["bytes_en_cache"],
           e["bytes_con_salto"], e["sha12_con_salto"],
           e["bytes_sin_salto"], e["sha12_sin_salto"]))
print()
print("--- distribucion de tamanos 7047/7048 en cache ---")
from collections import Counter
print(" ", Counter(e["bytes_en_cache"] for e in res["cuerpos"]
                   if e["bytes_en_cache"] in (7047, 7048)))
