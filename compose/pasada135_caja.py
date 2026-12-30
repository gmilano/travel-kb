#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 135 -- `135-D5`. **NO ESTABA SELLADO.** Se mide porque `135-P6` trajo un
repositorio LATAM cuyo `LICENSE.md` de 5.419 B el lector declara `CONCEDE=False,
familia=None` -- es decir, lo archiva en el MISMO cajon que «no encontramos nada» --
cuando el fichero es la **PolyForm Noncommercial License 1.0.0** y dice, con todas sus
letras, *«The licensor grants you a copyright license»*.

CAUSA MEDIDA: `familia()` busca con `re.I` («Insensible a caja», dice su propia cadena de
documentacion) y `concede()` busca con `re.M | re.S` y **SIN `re.I`**. El patron
`Licensor (hereby )?grants You` exige `L` y `You` en MAYUSCULA; PolyForm escribe
*«The licensor grants you»*. **Dos letras de caja separan «este repositorio te concede una
licencia» de «sin concesion localizable».**

🔑 Y el filo: la 133 REFUTO barrer variantes de CAJA en los NOMBRES DE FICHERO (296
peticiones, 0 repositorios). De ahi se podia concluir «la caja no importa». Importa --
en el CONTENIDO, que es el lugar contrario, y sin gastar una sola peticion de red.

Se MIDE y se NOMINA. No se adopta aqui (`128-P1`): cambiar `concede()` moveria la semantica
de celdas ya publicadas, y el cambio hay que medirlo sobre el corpus entero antes.
"""
import os, re, json, glob, importlib.util, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
def L(n, a):
    s = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
V6 = L("lector_concesion_v6.py", "V6")

def concede_con_caja(txt):
    v = [n for n, p in V6.VERBO_OTORGA if re.search(p, txt, re.M | re.S | re.I)]
    return bool(v), v

if __name__ == "__main__":
    if not V6.autotest(): sys.exit("🔴 controles no pasan")
    print()
    # --- control: el caso que lo descubrio, y un negativo al lado (`89-D2`)
    poly = open(os.path.join(AQUI, "pasada135_cuerpos",
                "cgarza880615_erp-agencia-viajes__main__LICENSE.md"), encoding="utf-8").read()
    print("CONTROL + PolyForm   sin re.I: %-5s   con re.I: %-5s %s"
          % (V6.concede(poly)[0], concede_con_caja(poly)[0], concede_con_caja(poly)[1]))
    neg = "This repository contains no licence of any kind. All rights reserved."
    print("CONTROL - sin licencia  sin re.I: %-5s   con re.I: %-5s"
          % (V6.concede(neg)[0], concede_con_caja(neg)[0]))
    assert not concede_con_caja(neg)[0], "🔴 el control negativo concede"
    print()
    cuerpos = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        if d.endswith("135_cuerpos"): continue
        for f in sorted(os.listdir(d)): cuerpos[f] = os.path.join(d, f)
    cambian, nuevos = [], []
    for n, r in sorted(cuerpos.items()):
        t = open(r, encoding="utf-8", errors="replace").read()
        a = V6.concede(t)[0]; b, vb = concede_con_caja(t)
        if a != b:
            cambian.append((n, a, b, vb))
            if b: nuevos.append(n)
    print("== impacto de `re.I` en `concede()` sobre los %d cuerpos sellados ==" % len(cuerpos))
    print("  veredictos que CAMBIAN: %d   (pasan a conceder: %d, dejan de conceder: %d)"
          % (len(cambian), len(nuevos), len(cambian) - len(nuevos)))
    for n, a, b, vb in cambian:
        print("   %s %-54s %s -> %s  %s" % ("+" if b else "🔴", n[:54], a, b, vb[:2]))
    json.dump({"n_cuerpos": len(cuerpos), "cambian": len(cambian), "pasan_a_conceder": len(nuevos),
               "detalle": [{"cuerpo": n, "sin_reI": a, "con_reI": b, "verbos": vb}
                           for n, a, b, vb in cambian],
               "polyform_sin_reI": V6.concede(poly)[0], "polyform_con_reI": concede_con_caja(poly)[0]},
              open(os.path.join(AQUI, "pasada135_caja.json"), "w"), ensure_ascii=False, indent=1)
