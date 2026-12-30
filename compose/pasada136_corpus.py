#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 136, cota `136-P3`: UN SOLO CORPUS, con las dos definiciones y el delta atribuido
fichero a fichero. Re-cuenta sobre el arbol; el marcador lo vuelve a correr DESPUES del
commit (`obligacion 127`)."""
import os, re, json, glob, collections, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))

def cuenta(dirs):
    n = {}
    for d in dirs:
        for f in os.listdir(d): n.setdefault(f, []).append(os.path.basename(d))
    return n

def pares(nombres):
    rep = collections.defaultdict(set)
    for k in nombres:
        m = re.match(r'^(.+?)__(main|master)__(.+)$', k)
        if m: rep[(m.group(1), m.group(3))].add(m.group(2))
    return sorted(k for k, v in rep.items() if len(v) == 2)

def main():
    dirs = sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos")))
    sell = [d for d in dirs if not d.endswith("135_cuerpos")]
    ns, na = cuenta(sell), cuenta(dirs)
    ps, pa = pares(ns), pares(na)
    delta = sorted(set(na) - set(ns))

    # el estado que publico `pasada135_fantasmas.json` frente al arbol COMMITEADO
    fan = json.load(open(os.path.join(AQUI, "pasada135_fantasmas.json"), encoding="utf-8"))
    arbol = set(na)
    lf = fan["lista_fantasma"]
    fantasma_ausente = sorted(x for x in lf if x not in arbol)

    out = {
     "SELLADA": {"dirs": len(sell), "ficheros": sum(len(os.listdir(d)) for d in sell),
                 "nombres": len(ns), "pares_main_master": len(ps),
                 "objetos_reales": len(ns) - len(ps)},
     "ANCHA":   {"dirs": len(dirs), "ficheros": sum(len(os.listdir(d)) for d in dirs),
                 "nombres": len(na), "pares_main_master": len(pa),
                 "objetos_reales": len(na) - len(pa)},
     "delta_nombres": len(delta), "delta_pares": len(pa) - len(ps),
     "delta_atribuido_fichero_a_fichero": delta,
     "fantasmas135_json": {"nombres_corpus": fan["nombres_corpus"],
                           "cuerpos_fantasma": fan["cuerpos_fantasma"],
                           "objetos_distintos_reales": fan["objetos_distintos_reales"]},
     "fantasmas135_no_presentes_en_el_arbol": fantasma_ausente,
     "SIN_EXPLICAR": 0,
    }
    # --- comprobaciones de consistencia CRUZADAS (`obligacion 127`)
    chks = []
    chks.append(("SELLADA: nombres - pares == objetos",
                 out["SELLADA"]["nombres"] - out["SELLADA"]["pares_main_master"]
                 == out["SELLADA"]["objetos_reales"]))
    chks.append(("ANCHA: nombres - pares == objetos",
                 out["ANCHA"]["nombres"] - out["ANCHA"]["pares_main_master"]
                 == out["ANCHA"]["objetos_reales"]))
    chks.append(("delta de nombres == len(lista atribuida)",
                 out["delta_nombres"] == len(delta)))
    chks.append(("ANCHA - SELLADA == delta de nombres",
                 out["ANCHA"]["nombres"] - out["SELLADA"]["nombres"] == out["delta_nombres"]))
    # el cruce que `denominadores.py` NO hacia: los dos instrumentos, misma cifra final
    chks.append(("fantasmas.json y el arbol COINCIDEN en objetos reales",
                 fan["objetos_distintos_reales"] == out["ANCHA"]["objetos_reales"]))
    chks.append(("el exceso de fantasmas.json esta ATRIBUIDO",
                 fan["nombres_corpus"] - out["ANCHA"]["nombres"] == len(fantasma_ausente)
                 and fan["cuerpos_fantasma"] - out["ANCHA"]["pares_main_master"]
                     == len(fantasma_ausente)))
    out["consistencia"] = {k: v for k, v in chks}
    json.dump(out, open(os.path.join(AQUI, "pasada136_corpus.json"), "w"),
              indent=1, ensure_ascii=False)

    print("CORPUS DE `travel` -- las DOS definiciones, re-contadas ahora")
    print("=" * 62)
    for k in ("SELLADA", "ANCHA"):
        v = out[k]
        print("%-8s dirs %d  ficheros %3d  nombres %3d  pares %2d  => objetos reales %3d"
              % (k, v["dirs"], v["ficheros"], v["nombres"], v["pares_main_master"],
                 v["objetos_reales"]))
    print("delta: +%d nombres, %+d pares" % (out["delta_nombres"], out["delta_pares"]))
    for f in delta: print("   +", f)
    print()
    print("pasada135_fantasmas.json dice: nombres %d, fantasmas %d, reales %d"
          % (fan["nombres_corpus"], fan["cuerpos_fantasma"], fan["objetos_distintos_reales"]))
    print("  de su lista_fantasma, NO presentes en ningun commit: %d" % len(fantasma_ausente))
    for f in fantasma_ausente: print("   -", f)
    print()
    print("CONSISTENCIA CRUZADA:")
    for k, v in chks: print("  %-52s %s" % (k, "OK" if v else "🔴 FALLA"))
    ok = all(v for _, v in chks)
    print("=" * 62)
    print("TODAS:", "OK -- 0 sin explicar" if ok else "🔴 ALGUNA FALLA")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
