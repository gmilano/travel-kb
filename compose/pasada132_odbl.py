#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`132-P1` + `132-D1`: el verbo de ODbL, y el salto de linea dentro del verbo BSD.

CERO RED. Se prueba contra los 24 canonicos ANTES de aceptar nada.
"""
import json, os, re, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "lector", os.path.join(AQUI, "lector_concesion_v4.py"))
lector = importlib.util.module_from_spec(spec); spec.loader.exec_module(lector)

SPDX = os.path.join(AQUI, "pasada130_spdx")
canon = {}
for f in sorted(os.listdir(SPDX)):
    if f.endswith(".txt"):
        canon[f[:-4]] = open(os.path.join(SPDX, f), encoding="utf-8",
                             errors="replace").read()

out = {}

# ---------------- `132-P1`: patron candidato para ODbL-1.0
CAND = r'grants to You a worldwide, royalty-free, non-exclusive'
disparos = sorted([k for k, t in canon.items() if re.search(CAND, t, re.M)])
out["P1"] = {
    "patron": CAND,
    "dispara_sobre": disparos,
    "dispara_sobre_ODbL": "ODbL-1.0" in disparos,
    "falsos_positivos_entre_los_otros_23": [d for d in disparos if d != "ODbL-1.0"],
    "n_falsos_positivos": len([d for d in disparos if d != "ODbL-1.0"]),
}

# ---------------- `132-D1`: el verbo BSD y el salto de linea
BSD = r'Redistribution and use in source and binary forms.{0,200}?are permitted'
cuerpos_dirs = [os.path.join(AQUI, "pasada128_cuerpos"),
                os.path.join(AQUI, "pasada132_cuerpos")]
afectados = []
for d in cuerpos_dirs:
    if not os.path.isdir(d):
        continue
    for f in sorted(os.listdir(d)):
        ruta = os.path.join(d, f)
        if not os.path.isfile(ruta):
            continue
        t = open(ruta, encoding="utf-8", errors="replace").read()
        sin = bool(re.search(BSD, t, re.M))
        con = bool(re.search(BSD, t, re.M | re.S))
        if con and not sin:
            ok_antes, _, _, _ = lector.concede(t)
            afectados.append({
                "dir": os.path.basename(d), "fichero": f,
                "CONCEDE_antes": ok_antes,
                "cambia_veredicto": not ok_antes,
            })
out["D1"] = {
    "patron": BSD,
    "canonicos_que_casan_SIN_dotall": sorted(
        [k for k, t in canon.items() if re.search(BSD, t, re.M)]),
    "canonicos_que_casan_CON_dotall": sorted(
        [k for k, t in canon.items() if re.search(BSD, t, re.M | re.S)]),
    "cuerpos_reales_que_SOLO_casan_con_dotall": afectados,
    "n_cuerpos_afectados": len(afectados),
    "n_cuerpos_que_CAMBIAN_veredicto": sum(1 for a in afectados if a["cambia_veredicto"]),
}

# ---------------- anti-regresion del arreglo dotall sobre los 24
reg = []
for k, t in canon.items():
    a, _, _, _ = lector.concede(t)
    # simula: añadir dotall SOLO al patron BSD
    v2 = [n for n, p in lector.VERBO_OTORGA
          if re.search(p, t, re.M | (re.S if p == BSD else 0))]
    if bool(v2) != a:
        reg.append({"texto": k, "antes": a, "despues": bool(v2)})
out["D1_antirregresion_24_canonicos"] = {
    "cambios": reg, "n_cambios": len(reg),
    "nota": "0 cambios = el arreglo no toca ningun canonico; su efecto es solo sobre ficheros REALES",
}

print(json.dumps(out, indent=1, ensure_ascii=False))
