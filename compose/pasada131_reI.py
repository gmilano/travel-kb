#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`131-P1`: delta de anadir re.I a concede(), sobre la poblacion CORRECTA.

`131-M1` refuto la premisa de la nominacion 1: las 97 celdas de ausencia NO tienen
cuerpo (1 de 98). La poblacion que la bandera PUEDE mover son los cuerpos cacheados.
"""
import os, re, json, importlib.util
spec = importlib.util.spec_from_file_location("lector", "compose/lector_concesion_v4.py")
L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)

def concede_I(txt):
    """IDENTICA a concede(), con re.I anadido. Un solo flag de diferencia."""
    v = [n for n, p in L.VERBO_OTORGA if re.search(p, txt, re.M | re.I)]
    return bool(v), v

res = {"cuerpos": {}, "cambian": [], "n_cuerpos": 0, "n_repos": 0}
D = "compose/pasada128_cuerpos"
repos = set()
for f in sorted(os.listdir(D)):
    txt = open(os.path.join(D, f), encoding="utf-8", errors="replace").read()
    base, ok0 = f.split("__")[0], L.concede(txt)[0]
    ok1, v1 = concede_I(txt)
    repos.add(base)
    res["n_cuerpos"] += 1
    if ok0 != ok1:
        res["cambian"].append({"fichero": f, "sin_reI": ok0, "con_reI": ok1,
                               "familia": L.familia(txt)[0], "verbos_nuevos": v1})
res["n_repos"] = len(repos)
res["n_cambian"] = len(res["cambian"])
res["repos_que_cambian"] = sorted(set(c["fichero"].split("__")[0] for c in res["cambian"]))

# control: los 24 textos canonicos, para reproducir lo que la 130 midio
S = "compose/pasada130_spdx"
can = {}
for f in sorted(os.listdir(S)):
    txt = open(os.path.join(S, f), encoding="utf-8", errors="replace").read()
    a = L.concede(txt)[0]; b = concede_I(txt)[0]
    can[f[:-4]] = {"sin_reI": a, "con_reI": b, "cambia": a != b}
res["canonicos"] = can
res["canonicos_que_cambian"] = [k for k, v in can.items() if v["cambia"]]
res["canonicos_que_SIGUEN_sin_conceder"] = [k for k, v in can.items() if not v["con_reI"]]
print(json.dumps(res, ensure_ascii=False, indent=1))
