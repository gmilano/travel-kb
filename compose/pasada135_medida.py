#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 135 -- mide `135-P1` y `135-P2` con `lector_concesion_v7.py`. CERO RED.

Se mide sobre los **396 nombres del corpus SELLADO** (los 5 directorios de la 126/127/128/
132/133), y APARTE sobre los **360 objetos distintos reales** (`135-D1`: 36 de los 396 son
cuerpos `__master__` fantasma, byte-identicos a su `__main__`, cuya rama `master` NO EXISTE).
Se publican LOS DOS denominadores: el sellado, porque es el que la cota cito, y el real.
"""
import os, sys, json, glob, re, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
def L(n, a):
    s = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
V7 = L("lector_concesion_v7.py", "V7"); V6 = V7.V6; ART = V7.ART

if not (V6.autotest() and ART.controles() and V7.autotest()):
    sys.exit("🔴 controles no pasan -- no se publica nada")
print()

cuerpos = {}
for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
    if d.endswith("135_cuerpos"): continue
    for f in sorted(os.listdir(d)): cuerpos[f] = os.path.join(d, f)

fant = set(json.load(open(os.path.join(AQUI, "pasada135_denominador.json")))["lista"])
EXCLUIR_NUMERADOR = re.compile(r'^spdx_license-list-data__')   # conjunto de VALIDACION, `Patrón 276`

res = {}
for n, ruta in cuerpos.items():
    txt = open(ruta, encoding="utf-8", errors="replace").read()
    r = V7.lee(txt); r["fantasma"] = n in fant; r["spdx"] = bool(EXCLUIR_NUMERADOR.match(n))
    res[n] = r

reales = {n: r for n, r in res.items() if not r["fantasma"]}

# ---------------------------------------------------------------- `135-P1`
desac = sorted(n for n, r in res.items() if r["DESACUERDO"])
desac_reales = sorted(n for n, r in reales.items() if r["DESACUERDO"])
print("== `135-P1` DESACUERDOS titulo <-> articulado ==")
print("  sobre los 396 sellados: %d    ·    sobre los %d reales: %d"
      % (len(desac), len(reales), len(desac_reales)))
for n in desac_reales:
    r = res[n]
    print("   ⚠ %-54s titulo=%-16s articulado=%-10s (%s)"
          % (n[:54], r["titulo"], r["articulado"], r["via_articulado"][:28]))

# REGRESION: ningun cuerpo que hoy nombra familia con v6 cambia de familia publicable
regres = [(n, r["titulo"], r["familia_publicable"]) for n, r in reales.items()
          if r["titulo"] is not None and not r["DESACUERDO"]
          and r["familia_publicable"] != r["titulo"]]
print("\n  REGRESIONES de familia (v6.titulo -> v7.publicable, excluido el desacuerdo): %d" % len(regres))
for n, a, b in regres[:10]: print("     🔴 %s: %s -> %s" % (n[:56], a, b))

# ---------------------------------------------------------------- `135-P2`
def residuo(d, etiqueta):
    r6 = sorted(n for n, r in d.items() if r["concede"] and r["titulo"] is None)
    r7 = sorted(n for n, r in d.items() if r["concede"] and r["familia_publicable"] is None
                and not r["DESACUERDO"])
    r7_num = [n for n in r7 if not d[n]["spdx"]]
    print("\n== `135-P2` RESIDUO «CONCEDE + sin familia» (%s, n=%d) ==" % (etiqueta, len(d)))
    print("  solo titulo (como v6): %d   ·   con articulado (v7): %d   ·   "
          "numerador de la cota (sin SPDX): %d" % (len(r6), len(r7), len(r7_num)))
    for n in r7:
        print("   · %-56s %6dB  %s%s" % (n[:56], d[n]["bytes"], d[n]["cabecera"][:40],
                                         "   [SPDX, fuera del numerador]" if d[n]["spdx"] else ""))
    return r6, r7, r7_num

r6s, r7s, r7s_num = residuo(res, "396 sellados")
r6r, r7r, r7r_num = residuo(reales, "%d reales" % len(reales))

# que nombro el articulado que el titulo no podia
rescatados = sorted(n for n, r in reales.items()
                    if r["concede"] and r["titulo"] is None and r["articulado"] is not None)
print("\n== cuerpos que el ARTICULADO nombra y el TITULO no puede: %d ==" % len(rescatados))
for n in rescatados:
    print("   + %-54s -> %-8s (%s)" % (n[:54], res[n]["articulado"], res[n]["via_articulado"]))

json.dump({"n_sellado": len(res), "n_reales": len(reales), "n_fantasmas": len(res) - len(reales),
           "desacuerdos_sellado": desac, "desacuerdos_reales": desac_reales,
           "regresiones_familia": regres,
           "residuo_solo_titulo_sellado": r6s, "residuo_v7_sellado": r7s,
           "residuo_solo_titulo_reales": r6r, "residuo_v7_reales": r7r,
           "residuo_v7_numerador": r7r_num,
           "rescatados_por_articulado": {n: res[n]["articulado"] for n in rescatados},
           "detalle": res},
          open(os.path.join(AQUI, "pasada135_medida.json"), "w"), ensure_ascii=False, indent=1)
