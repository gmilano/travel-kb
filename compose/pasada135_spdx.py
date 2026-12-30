#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 135 -- `135-M3`. **NO ESTABA SELLADO.** CERO RED.

`CarregaErvilhas/nap-dashboard` trae en su fichero de licencia la linea
`SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0`: una declaracion LEGIBLE POR MAQUINA,
normalizada, en el propio cuerpo. Es un CUARTO canal (titulo, articulado, concede, y este),
y el lector de esta KB **no lo lee en absoluto** -- ni v5, ni v6, ni el v7 de esta pasada.

Se mide: cuantos cuerpos lo traen, si coincide con lo que dicen los otros canales, y que
parte del residuo y de los desacuerdos resolveria por si solo.
"""
import os, re, json, glob, importlib.util, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
def L(n, a):
    s = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
V7 = L("lector_concesion_v7.py", "V7")

# La linea SPDX normalizada. `\b` al final para no cortar `MIT` dentro de `MITNFA`.
SPDX = re.compile(r'SPDX-License-Identifier:\s*([A-Za-z0-9][\w.+-]*(?:\s+(?:OR|AND|WITH)\s+[\w.+-]+)*)')

def identificador(txt):
    m = SPDX.search(txt)
    return m.group(1).strip() if m else None

def autotest():
    casos = [("+ PolyForm", "SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0", "PolyForm-Noncommercial-1.0.0"),
             ("+ expresion OR", "SPDX-License-Identifier: MIT OR Apache-2.0", "MIT OR Apache-2.0"),
             ("- sin linea", "MIT License\n\nPermission is hereby granted", None),
             # 🔴 negativo con trampa: la frase SUELTA no es la linea normalizada
             ("- solo menciona SPDX", "See the SPDX license list for identifiers.", None)]
    ok = True
    for nom, txt, esp in casos:
        got = identificador(txt); bien = got == esp; ok = ok and bien
        print("  %-24s esperado=%-30s medido=%-30s %s" % (nom, esp, got, "OK" if bien else "🔴 FALLA"))
    print("CONTROLES SPDX:", "PASAN" if ok else "🔴 NO PASAN")
    return ok

if __name__ == "__main__":
    if not autotest(): sys.exit("🔴 controles no pasan")
    print()
    cuerpos = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in sorted(os.listdir(d)): cuerpos[f] = os.path.join(d, f)
    med = json.load(open(os.path.join(AQUI, "pasada135_medida.json")))
    desac = set(med["desacuerdos_reales"]); residuo = set(med["residuo_v7_sellado"])
    con, detalle = 0, {}
    for n, r in sorted(cuerpos.items()):
        t = open(r, encoding="utf-8", errors="replace").read()
        i = identificador(t)
        if i is None: continue
        con += 1
        v = V7.lee(t)
        detalle[n] = {"spdx": i, "titulo": v["titulo"], "articulado": v["articulado"],
                      "concede": v["concede"], "en_desacuerdo": n in desac, "en_residuo": n in residuo}
    print("== cuerpos con linea `SPDX-License-Identifier`: %d de %d ==" % (con, len(cuerpos)))
    for n, r in sorted(detalle.items()):
        marca = "⚠DESACUERDO" if r["en_desacuerdo"] else ("·RESIDUO" if r["en_residuo"] else "")
        print("   %-50s SPDX=%-30s tit=%-12s art=%-8s %s"
              % (n[:50], r["spdx"][:30], str(r["titulo"])[:12], str(r["articulado"])[:8], marca))
    # cuantos de los que el SPDX nombra estaban SIN nombre por los otros canales
    rescata = [n for n, r in detalle.items() if r["titulo"] is None and r["articulado"] is None]
    print("\n  cuerpos que SOLO el SPDX nombra (titulo y articulado callados): %d" % len(rescata))
    for n in rescata: print("     + %-50s -> %s" % (n[:50], detalle[n]["spdx"]))
    json.dump({"n_cuerpos": len(cuerpos), "con_spdx": con,
               "solo_spdx_los_nombra": rescata, "detalle": detalle},
              open(os.path.join(AQUI, "pasada135_spdx.json"), "w"), ensure_ascii=False, indent=1)
