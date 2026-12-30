#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 136 -- la medida de `136-P1` y `136-P2`, contra la linea base COMMITEADA."""
import os, sys, json, glob, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
V8 = _carga("lector_concesion_v8.py", "V8")
BASE = json.load(open(os.path.join(AQUI, "pasada136_base.json"), encoding="utf-8"))

LOS_9 = ["CarregaErvilhas_nap-dashboard__main__LICENSE", "Jxck-S_plane-notify__main__LICENSE",
         "MikkoParkkola_trvl__main__LICENSE", "SauloCruz_TipPool__main__LICENSE",
         "abenassi_argentina-data-mcp__master__LICENSE",
         "cotletdev_omio-api-mcp-server__main__LICENSE", "jeangnc_us-visa-bot__main__LICENSE",
         "mater1996_travel-planning__main__LICENSE", "n8n-io_n8n__master__LICENSE.md"]

def main():
    if not V8.autotest(verboso=False):
        print("🔴 controles de v8 NO pasan: no se mide nada"); return 1
    idx = {}
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        for f in sorted(os.listdir(d)): idx.setdefault(f, os.path.join(d, f))
    nuevo = {}
    for nom, ruta in idx.items():
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        nuevo[nom] = V8.analiza(txt)

    b = BASE["base"]
    # ---- REGRESIONES: un cuerpo que HOY nombra familia y pasa a nombrar OTRA familia.
    # `135-P1` dejo escrito que GPL -> GPL-3.0 es REFINA, no cambio de familia. Aqui se
    # aplica el mismo criterio y se publican las dos cuentas por separado.
    def raiz(f):
        if f is None: return None
        f = f.upper().replace("_", "-")
        for pre in ("POLYFORM", "CC-BY-NC", "CC-BY", "AGPL", "LGPL", "GPL", "BSD",
                    "APACHE", "MPL", "ELASTIC", "MIT"):
            if f.startswith(pre): return pre
        return f.split("-")[0]
    regresiones, refinas = [], []
    for nom, v in b.items():
        viejo, nue = v["familia"], nuevo[nom]["familia_NOMBRADA"]
        if viejo is None or viejo == nue: continue
        (refinas if raiz(viejo) == raiz(nue) else regresiones).append(
            {"cuerpo": nom, "v6": viejo, "v8": nue, "via_v8": nuevo[nom]["via_familia"]})

    # ---- LOS 9
    los9 = []
    for n in LOS_9:
        r = nuevo[n]
        los9.append({"cuerpo": n, "familia": r["familia_NOMBRADA"], "via": r["via_familia"],
                     "CONCEDE": r["CONCEDE"], "SPDX": r["SPDX"],
                     "NO_FACTURABLE": r["NO_FACTURABLE"],
                     "atribuye_OSL_AFL": any("OSL/AFL" in v for v in r["verbos"]),
                     "verbos": r["verbos"], "niegan": r["niegan"]})
    con_fam = sum(1 for x in los9 if x["familia"])
    osl = sum(1 for x in los9 if x["atribuye_OSL_AFL"])

    # ---- 136-P2: `All rights reserved`
    cual, desn = [], []
    for nom, r in nuevo.items():
        if any("CUALIFICADA" in g for g in r["niegan"]):
            cual.append({"cuerpo": nom, "CONCEDE": r["CONCEDE"],
                         "familia": r["familia_NOMBRADA"]})
        if any("DESNUDA" in g for g in r["niegan"]):
            desn.append({"cuerpo": nom, "CONCEDE": r["CONCEDE"],
                         "familia": r["familia_NOMBRADA"]})
    # el numerador de la cota: disparan la negacion Y el mismo fichero concede
    ars_y_concede = [x for x in (cual + desn) if x["CONCEDE"]]

    # ---- canal SPDX
    con_spdx = {n: r["SPDX"] for n, r in nuevo.items() if r["SPDX"]}
    solo_spdx = [n for n, r in nuevo.items() if r["SPDX"] and not r["familia_NOMBRADA"]]
    spdx_discrepa = [{"cuerpo": n, "SPDX": r["SPDX"], "familia": r["familia_NOMBRADA"]}
                     for n, r in nuevo.items()
                     if r["SPDX"] and r["familia_NOMBRADA"]
                     and r["SPDX"].upper().replace("_", "-").split()[0]
                         not in r["familia_NOMBRADA"].upper().replace("_", "-")
                     and r["familia_NOMBRADA"].upper().split("-")[0]
                         not in r["SPDX"].upper()]
    # ---- mencion de procedencia (el defecto de `Jxck-S`)
    mencionadas = [{"cuerpo": n, "familia": r["familia_NOMBRADA"],
                    "titulo": r["titulo"][:70]}
                   for n, r in nuevo.items() if r["via_familia"] == "MENCIONADA"]

    out = {"n_cuerpos": len(nuevo),
           "con_familia_v6": BASE["con_familia_NOMBRADA"],
           "con_familia_v8": sum(1 for r in nuevo.values() if r["familia_NOMBRADA"]),
           "CONCEDEN_v6": BASE["CONCEDEN"],
           "CONCEDEN_v8": sum(1 for r in nuevo.values() if r["CONCEDE"]),
           "REGRESIONES_de_familia": len(regresiones), "detalle_regresiones": regresiones,
           "REFINAS": len(refinas), "detalle_refinas": refinas,
           "los_9": los9, "los_9_con_familia": con_fam, "los_9_atribuyen_OSL_AFL": osl,
           "no_facturables_total": sum(1 for r in nuevo.values() if r["NO_FACTURABLE"]),
           "P2_reserva_CUALIFICADA": cual, "P2_reserva_DESNUDA": len(desn),
           "P2_numerador_ARS_y_concede": len(ars_y_concede),
           "P2_detalle": ars_y_concede,
           "spdx_con_linea": len(con_spdx), "spdx_solo_lo_nombra": solo_spdx,
           "spdx_discrepa": spdx_discrepa,
           "via_MENCIONADA": len(mencionadas), "detalle_mencionadas": mencionadas}
    json.dump(out, open(os.path.join(AQUI, "pasada136_medida.json"), "w"),
              indent=1, ensure_ascii=False)

    print("cuerpos medidos                    %4d" % out["n_cuerpos"])
    print("con familia NOMBRADA   v6 -> v8    %4d -> %d" % (out["con_familia_v6"], out["con_familia_v8"]))
    print("CONCEDEN               v6 -> v8    %4d -> %d" % (out["CONCEDEN_v6"], out["CONCEDEN_v8"]))
    print("REGRESIONES de familia             %4d   <-- falsador de 136-P1 si > 0" % out["REGRESIONES_de_familia"])
    print("REFINAS (misma familia, mas fina)  %4d" % out["REFINAS"])
    print("no facturables identificados       %4d" % out["no_facturables_total"])
    print()
    print("--- 136-P1: LOS 9 ---")
    print("%-44s %-30s %-5s %-5s %s" % ("cuerpo", "familia v8", "CONC", "OSL?", "SPDX"))
    for x in los9:
        print("%-44s %-30s %-5s %-5s %s" % (x["cuerpo"][:44], x["familia"], x["CONCEDE"],
                                            "SI" if x["atribuye_OSL_AFL"] else "no",
                                            x["SPDX"] or "-"))
    print("  => con familia %d de 9 ; atribuyen OSL/AFL %d de 9" % (con_fam, osl))
    print()
    print("--- 136-P2: `All rights reserved` ---")
    print("  CUALIFICADA (no niega) : %d  %s" % (len(cual), [x["cuerpo"][:34] for x in cual]))
    print("  DESNUDA                : %d" % len(desn))
    print("  NUMERADOR (dispara Y el fichero concede): %d   <-- bar >= 3" % len(ars_y_concede))
    for x in ars_y_concede: print("      %-46s %s" % (x["cuerpo"][:46], x["familia"]))
    print()
    print("--- canal SPDX ---")
    print("  cuerpos con linea SPDX     : %d" % out["spdx_con_linea"])
    print("  SOLO el SPDX los nombra    : %d  %s" % (len(solo_spdx), [s[:34] for s in solo_spdx]))
    print("  SPDX DISCREPA del titulo   : %d" % len(spdx_discrepa))
    for x in spdx_discrepa: print("      %-44s spdx=%-22s titulo=%s" % (x["cuerpo"][:44], x["SPDX"], x["familia"]))
    print()
    print("--- via MENCIONADA (procedencia, no autodesignacion): %d" % out["via_MENCIONADA"])
    for x in mencionadas: print("      %-44s -> %-22s %s" % (x["cuerpo"][:44], x["familia"], x["titulo"][:46]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
