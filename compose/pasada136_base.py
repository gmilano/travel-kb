#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 136 -- LINEA BASE con v6, antes de tocar nada.

Sirve a `136-P1` (0 regresiones) y a `136-P2` (`All rights reserved`).
Se guarda en JSON para que el marcador compare contra un fichero COMMITEADO y no
contra un numero recordado (`obligacion 125` / `135-P4`).
"""
import os, sys, json, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))

def _carga(nombre, alias):
    spec = importlib.util.spec_from_file_location(alias, os.path.join(AQUI, nombre))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

V6 = _carga("lector_concesion_v6.py", "V6")

LOS_9 = ["CarregaErvilhas_nap-dashboard__main__LICENSE",
         "Jxck-S_plane-notify__main__LICENSE",
         "MikkoParkkola_trvl__main__LICENSE",
         "SauloCruz_TipPool__main__LICENSE",
         "abenassi_argentina-data-mcp__master__LICENSE",
         "cotletdev_omio-api-mcp-server__main__LICENSE",
         "jeangnc_us-visa-bot__main__LICENSE",
         "mater1996_travel-planning__main__LICENSE",
         "n8n-io_n8n__master__LICENSE.md"]

def corpus():
    """Indice nombre -> ruta. TODOS los directorios (la definicion ANCHA).

    136-P3 publica las dos definiciones; aqui se usa la ancha a proposito, para que
    ningun cuerpo quede fuera de la medida de regresion.
    """
    idx = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in sorted(os.listdir(d)):
            idx.setdefault(f, os.path.join(d, f))
    return idx

def main():
    idx = corpus()
    base = {}
    for nom, ruta in idx.items():
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        r = V6.analiza(txt)
        base[nom] = {"familia": r["familia_NOMBRADA"], "via": r["via_familia"],
                     "CONCEDE": r["CONCEDE"], "verbos": r["verbos"],
                     "punteros": r["punteros"], "niegan": r["niegan"],
                     "bytes": r["bytes"]}
    con_fam = [n for n, v in base.items() if v["familia"]]
    out = {"n_cuerpos": len(base),
           "con_familia_NOMBRADA": len(con_fam),
           "sin_familia": len(base) - len(con_fam),
           "CONCEDEN": sum(1 for v in base.values() if v["CONCEDE"]),
           "los_9_hoy": {n: {"familia": base[n]["familia"], "CONCEDE": base[n]["CONCEDE"],
                             "verbos": base[n]["verbos"], "niegan": base[n]["niegan"]}
                         for n in LOS_9 if n in base},
           "los_9_ausentes": [n for n in LOS_9 if n not in base],
           "base": base}
    json.dump(out, open(os.path.join(AQUI, "pasada136_base.json"), "w"),
              indent=1, ensure_ascii=False)
    print("cuerpos                     %4d" % out["n_cuerpos"])
    print("con familia NOMBRADA        %4d" % out["con_familia_NOMBRADA"])
    print("sin familia                 %4d" % out["sin_familia"])
    print("CONCEDEN (v6, sin re.I)     %4d" % out["CONCEDEN"])
    print()
    print("--- LOS 9 DE `135-D5`, HOY CON v6 ---")
    print("%-46s %-26s %-8s %s" % ("cuerpo", "familia", "CONCEDE", "niega"))
    for n in LOS_9:
        if n not in base: print("%-46s AUSENTE" % n[:46]); continue
        v = base[n]
        print("%-46s %-26s %-8s %s" % (n[:46], v["familia"], v["CONCEDE"],
                                       ";".join(v["niegan"])[:40]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
